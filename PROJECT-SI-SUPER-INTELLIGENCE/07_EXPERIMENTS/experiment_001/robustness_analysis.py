
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


REQUIRED_COLUMNS = [
    "seed",
    "fixed_reward",
    "adaptive_reward",
    "post_change_fixed_reward",
    "post_change_adaptive_reward",
]


def load_results(csv_path):
    """Load and validate the experiment results CSV."""
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    data = pd.read_csv(csv_path)

    missing = [
        column
        for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    if len(data) < 2:
        raise ValueError("At least two paired trials are required.")

    for column in REQUIRED_COLUMNS:
        data[column] = pd.to_numeric(
            data[column],
            errors="raise"
        )

        if not np.isfinite(data[column].to_numpy()).all():
            raise ValueError(
                f"Column contains non-finite values: {column}"
            )

    if data["seed"].duplicated().any():
        raise ValueError("Duplicate seed values found.")

    return data


def bootstrap_mean_ci(
    differences,
    resamples=10000,
    confidence_level=0.95,
    random_seed=20261228
):
    """Calculate a percentile bootstrap confidence interval."""
    differences = np.asarray(differences, dtype=float)

    if differences.ndim != 1 or len(differences) < 2:
        raise ValueError("At least two one-dimensional differences required.")

    if not np.isfinite(differences).all():
        raise ValueError("Differences must contain only finite values.")

    if not isinstance(resamples, int) or isinstance(resamples, bool):
        raise ValueError("resamples must be an integer.")

    if resamples < 1000:
        raise ValueError("Use at least 1000 bootstrap resamples.")

    if not 0 < confidence_level < 1:
        raise ValueError("confidence_level must be between 0 and 1.")

    rng = np.random.default_rng(random_seed)

    sampled = rng.choice(
        differences,
        size=(resamples, len(differences)),
        replace=True
    )

    bootstrap_means = sampled.mean(axis=1)

    alpha = 1 - confidence_level

    lower, upper = np.quantile(
        bootstrap_means,
        [alpha / 2, 1 - alpha / 2]
    )

    return {
        "lower": float(lower),
        "upper": float(upper),
        "bootstrap_mean": float(bootstrap_means.mean()),
        "resamples": resamples,
    }


def analyze_differences(
    differences,
    resamples=10000,
    random_seed=20261228
):
    """Run multiple statistical checks on paired differences."""
    differences = np.asarray(differences, dtype=float)

    if differences.ndim != 1 or len(differences) < 2:
        raise ValueError("At least two paired differences are required.")

    if not np.isfinite(differences).all():
        raise ValueError("Differences must be finite.")

    n = len(differences)

    mean_difference = float(np.mean(differences))
    median_difference = float(np.median(differences))
    std_difference = float(np.std(differences, ddof=1))

    q1, q3 = np.quantile(differences, [0.25, 0.75])
    iqr = float(q3 - q1)

    lower_fence = float(q1 - 1.5 * iqr)
    upper_fence = float(q3 + 1.5 * iqr)

    outliers = differences[
        (differences < lower_fence)
        | (differences > upper_fence)
    ]

    # One-sample t-test: H0 says mean paired difference is zero.
    t_result = stats.ttest_1samp(
        differences,
        popmean=0
    )

    if std_difference > 0:
        standard_error = std_difference / np.sqrt(n)

        t_critical = stats.t.ppf(
            0.975,
            df=n - 1
        )

        t_ci = (
            mean_difference - t_critical * standard_error,
            mean_difference + t_critical * standard_error
        )

        cohens_dz = mean_difference / std_difference
    else:
        t_ci = (mean_difference, mean_difference)
        cohens_dz = None

    # Wilcoxon signed-rank test.
    if np.any(differences != 0):
        wilcoxon_result = stats.wilcoxon(
            differences,
            alternative="two-sided",
            method="auto"
        )

        wilcoxon_statistic = float(wilcoxon_result.statistic)
        wilcoxon_p_value = float(wilcoxon_result.pvalue)
    else:
        wilcoxon_statistic = None
        wilcoxon_p_value = None

    # Sign test: test whether positive and negative differences
    # are equally likely, ignoring zero differences.
    positive = int(np.sum(differences > 0))
    negative = int(np.sum(differences < 0))
    zero = int(np.sum(differences == 0))
    nonzero = positive + negative

    if nonzero > 0:
        sign_result = stats.binomtest(
            positive,
            n=nonzero,
            p=0.5,
            alternative="two-sided"
        )
        sign_p_value = float(sign_result.pvalue)
    else:
        sign_p_value = None

    bootstrap = bootstrap_mean_ci(
        differences,
        resamples=resamples,
        random_seed=random_seed
    )

    histogram_counts, histogram_edges = np.histogram(
        differences,
        bins=10
    )

    return {
        "n": n,
        "mean": mean_difference,
        "median": median_difference,
        "std": std_difference,
        "minimum": float(np.min(differences)),
        "maximum": float(np.max(differences)),
        "q1": float(q1),
        "q3": float(q3),
        "iqr": iqr,
        "outlier_count": int(len(outliers)),
        "outliers": outliers.tolist(),
        "positive": positive,
        "negative": negative,
        "zero": zero,
        "t_statistic": float(t_result.statistic),
        "t_p_value": float(t_result.pvalue),
        "t_ci": tuple(float(x) for x in t_ci),
        "cohens_dz": (
            float(cohens_dz)
            if cohens_dz is not None
            else None
        ),
        "wilcoxon_statistic": wilcoxon_statistic,
        "wilcoxon_p_value": wilcoxon_p_value,
        "sign_p_value": sign_p_value,
        "bootstrap": bootstrap,
        "histogram_counts": histogram_counts.tolist(),
        "histogram_edges": histogram_edges.tolist(),
    }


def print_report(name, result):
    """Print a readable statistical report."""
    print()
    print("=" * 60)
    print(name)
    print("=" * 60)

    print(f"Paired trials: {result['n']}")
    print(f"Mean difference: {result['mean']:.4f}")
    print(f"Median difference: {result['median']:.4f}")
    print(f"Standard deviation: {result['std']:.4f}")

    print(
        f"Q1: {result['q1']:.4f} | "
        f"Q3: {result['q3']:.4f} | "
        f"IQR: {result['iqr']:.4f}"
    )

    print(
        f"Minimum: {result['minimum']:.4f} | "
        f"Maximum: {result['maximum']:.4f}"
    )

    print(f"Positive trials: {result['positive']}")
    print(f"Negative trials: {result['negative']}")
    print(f"Zero-difference trials: {result['zero']}")
    print(f"Potential Tukey outliers: {result['outlier_count']}")

    print("\nONE-SAMPLE PAIRED-DIFFERENCE T-TEST")
    print(f"t-statistic: {result['t_statistic']:.6f}")
    print(f"p-value: {result['t_p_value']:.10g}")
    print(
        "95% t confidence interval: "
        f"{result['t_ci']}"
    )
    print(f"Cohen's dz: {result['cohens_dz']}")

    print("\nBOOTSTRAP")
    bootstrap = result["bootstrap"]
    print(f"Resamples: {bootstrap['resamples']}")
    print(
        "95% percentile bootstrap CI: "
        f"({bootstrap['lower']:.4f}, "
        f"{bootstrap['upper']:.4f})"
    )

    print("\nWILCOXON SIGNED-RANK TEST")
    print(f"Statistic: {result['wilcoxon_statistic']}")
    print(f"p-value: {result['wilcoxon_p_value']}")

    print("\nSIGN TEST")
    print(f"Two-sided p-value: {result['sign_p_value']}")

    print("\nHISTOGRAM")
    for count, left, right in zip(
        result["histogram_counts"],
        result["histogram_edges"][:-1],
        result["histogram_edges"][1:]
    ):
        print(f"{left:9.2f} to {right:9.2f}: {count}")


def main():
    csv_path = Path("results") / "experiment_001_results.csv"

    data = load_results(csv_path)

    overall_differences = (
        data["adaptive_reward"] - data["fixed_reward"]
    ).to_numpy()

    post_change_differences = (
        data["post_change_adaptive_reward"]
        - data["post_change_fixed_reward"]
    ).to_numpy()

    print("PROJECT SI - STATISTICAL ROBUSTNESS ANALYSIS")
    print("=" * 60)
    print(f"CSV: {csv_path.resolve()}")
    print(f"Trials loaded: {len(data)}")
    print("Bootstrap resamples: 10000")
    print("Bootstrap random seed: 20261228")

    overall = analyze_differences(
        overall_differences,
        resamples=10000,
        random_seed=20261228
    )

    post_change = analyze_differences(
        post_change_differences,
        resamples=10000,
        random_seed=20261229
    )

    print_report("OVERALL REWARD DIFFERENCES", overall)
    print_report("POST-CHANGE REWARD DIFFERENCES", post_change)


if __name__ == "__main__":
    main()

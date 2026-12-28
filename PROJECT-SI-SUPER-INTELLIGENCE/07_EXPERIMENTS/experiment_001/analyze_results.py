
import csv
import statistics
from pathlib import Path

from scipy import stats

CSV_FILE = Path("results/experiment_001_results.csv")

def mean_confidence_interval(values, confidence=0.95):
    """
    Calculate a two-sided Student-t confidence interval
    for the population mean.
    """

    n = len(values)

    if n < 2:
        raise ValueError("At least two observations are required")

    mean_value = statistics.mean(values)
    standard_deviation = statistics.stdev(values)
    standard_error = standard_deviation / (n ** 0.5)

    critical_value = stats.t.ppf(
        (1 + confidence) / 2,
        df=n - 1
    )

    margin = critical_value * standard_error

    return (
        mean_value,
        mean_value - margin,
        mean_value + margin
    )

def analyze_results():
    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"CSV file not found: {CSV_FILE.resolve()}"
        )

    with CSV_FILE.open(
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if len(rows) < 2:
        raise ValueError("At least two trials are required")

    required_columns = {
        "seed",
        "fixed_reward",
        "adaptive_reward",
        "post_change_fixed_reward",
        "post_change_adaptive_reward"
    }

    missing = required_columns - set(rows[0].keys())

    if missing:
        raise ValueError(
            f"Missing CSV columns: {sorted(missing)}"
        )

    fixed = [
        float(row["fixed_reward"])
        for row in rows
    ]

    adaptive = [
        float(row["adaptive_reward"])
        for row in rows
    ]

    fixed_post = [
        float(row["post_change_fixed_reward"])
        for row in rows
    ]

    adaptive_post = [
        float(row["post_change_adaptive_reward"])
        for row in rows
    ]

    # Paired differences: Adaptive minus Fixed.
    overall_differences = [
        a - f for a, f in zip(adaptive, fixed)
    ]

    post_change_differences = [
        a - f for a, f in zip(adaptive_post, fixed_post)
    ]

    def report_comparison(name, differences):
        n = len(differences)
        mean_difference = statistics.mean(differences)
        sd_difference = statistics.stdev(differences)

        mean_value, ci_low, ci_high = (
            mean_confidence_interval(differences)
        )

        t_statistic, p_value = stats.ttest_rel(
            [0.0] * n,
            [-value for value in differences]
        )

        # Paired standardized effect size (Cohen's dz).
        effect_size = (
            mean_difference / sd_difference
            if sd_difference != 0 else float("inf")
        )

        print(f"\n{name}")
        print("-" * 45)
        print("Number of paired trials:", n)
        print("Mean difference:", mean_difference)
        print("Standard deviation:", sd_difference)
        print("95% confidence interval:", (ci_low, ci_high))
        print("Paired t-statistic:", t_statistic)
        print("Two-sided p-value:", p_value)
        print("Cohen's dz:", effect_size)

        if p_value < 0.05:
            print("Statistical result: Significant at 0.05 level")
        else:
            print("Statistical result: Not significant at 0.05 level")

    print("PROJECT SI - PAIRED STATISTICAL ANALYSIS")
    print("=" * 55)
    print("CSV:", CSV_FILE.resolve())
    print("Trials:", len(rows))

    report_comparison(
        "OVERALL REWARD COMPARISON",
        overall_differences
    )

    report_comparison(
        "POST-CHANGE REWARD COMPARISON",
        post_change_differences
    )

if __name__ == "__main__":
    analyze_results()
    
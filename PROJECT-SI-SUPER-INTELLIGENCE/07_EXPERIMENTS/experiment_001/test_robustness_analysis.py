
import numpy as np
import pandas as pd
import pytest

from robustness_analysis import (
    load_results,
    bootstrap_mean_ci,
    analyze_differences,
)


def test_bootstrap_is_reproducible():
    differences = np.array([2, 4, 1, 5, 3, 6])

    first = bootstrap_mean_ci(
        differences,
        resamples=2000,
        random_seed=42
    )

    second = bootstrap_mean_ci(
        differences,
        resamples=2000,
        random_seed=42
    )

    assert first == second


def test_bootstrap_interval_contains_sample_mean():
    differences = np.array([2, 4, 1, 5, 3, 6])

    result = bootstrap_mean_ci(
        differences,
        resamples=5000,
        random_seed=42
    )

    sample_mean = np.mean(differences)

    assert result["lower"] <= sample_mean
    assert sample_mean <= result["upper"]


def test_bootstrap_rejects_too_few_resamples():
    with pytest.raises(ValueError):
        bootstrap_mean_ci(
            [1, 2, 3],
            resamples=100
        )


def test_analysis_counts_positive_negative_and_zero():
    differences = np.array([5, 2, -1, 0, 3, -2])

    result = analyze_differences(
        differences,
        resamples=2000
    )

    assert result["positive"] == 3
    assert result["negative"] == 2
    assert result["zero"] == 1
    assert result["n"] == 6


def test_analysis_rejects_non_finite_values():
    with pytest.raises(ValueError):
        analyze_differences(
            [1, 2, np.nan, 4]
        )


def test_load_results_rejects_duplicate_seeds(tmp_path):
    data = pd.DataFrame({
        "seed": [1000, 1000],
        "fixed_reward": [500, 510],
        "adaptive_reward": [520, 530],
        "post_change_fixed_reward": [200, 205],
        "post_change_adaptive_reward": [250, 260],
    })

    csv_path = tmp_path / "duplicate.csv"
    data.to_csv(csv_path, index=False)

    with pytest.raises(ValueError):
        load_results(csv_path)


def test_load_results_rejects_missing_columns(tmp_path):
    data = pd.DataFrame({
        "seed": [1000, 1001],
        "fixed_reward": [500, 510],
    })

    csv_path = tmp_path / "incomplete.csv"
    data.to_csv(csv_path, index=False)

    with pytest.raises(ValueError):
        load_results(csv_path)


def test_analysis_detects_clear_positive_direction():
    differences = np.array([10, 12, 8, 11, 9, 13, 7, 10])

    result = analyze_differences(
        differences,
        resamples=2000
    )

    assert result["mean"] > 0
    assert result["positive"] == 8
    assert result["negative"] == 0

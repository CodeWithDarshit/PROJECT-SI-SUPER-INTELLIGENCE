
import pytest

from evaluate import evaluate_multiple_seeds

def test_evaluation_returns_requested_number_of_trials(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    results = evaluate_multiple_seeds(
        start_seed=10,
        number_of_trials=5,
        steps=100
    )

    assert len(results) == 5
    assert (tmp_path / "results" / "experiment_001_results.csv").exists()

def test_evaluation_rejects_one_trial():
    with pytest.raises(ValueError):
        evaluate_multiple_seeds(number_of_trials=1)
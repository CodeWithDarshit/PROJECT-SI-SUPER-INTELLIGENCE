
from experiments import run_experiment

def test_experiment_returns_results():
    result = run_experiment(seed=42, steps=200)

    assert "fixed_reward" in result
    assert "adaptive_reward" in result
    assert 0 <= result["fixed_rate"] <= 1
    assert 0 <= result["adaptive_rate"] <= 1

def test_experiment_is_reproducible():
    first = run_experiment(seed=42, steps=200)
    second = run_experiment(seed=42, steps=200)

    assert first["fixed_reward"] == second["fixed_reward"]
    assert first["adaptive_reward"] == second["adaptive_reward"]
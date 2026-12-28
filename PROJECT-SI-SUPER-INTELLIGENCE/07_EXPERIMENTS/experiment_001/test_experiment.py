
# from experiments import run_experiment

# def test_experiment_returns_results():
#     result = run_experiment(seed=42, steps=200)

#     assert "fixed_reward" in result
#     assert "adaptive_reward" in result
#     assert 0 <= result["fixed_rate"] <= 1
#     assert 0 <= result["adaptive_rate"] <= 1

# def test_experiment_is_reproducible():
#     first = run_experiment(seed=42, steps=200)
#     second = run_experiment(seed=42, steps=200)

#     assert first["fixed_reward"] == second["fixed_reward"]
#     assert first["adaptive_reward"] == second["adaptive_reward"]


import pytest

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

    assert first == second

def test_histories_have_correct_length():
    result = run_experiment(seed=42, steps=200)

    assert len(result["fixed_history"]) == 200
    assert len(result["adaptive_history"]) == 200
    assert len(result["adaptive_actions"]) == 200

def test_action_counts_equal_steps():
    result = run_experiment(seed=42, steps=200)

    assert sum(result["counts"].values()) == 200

def test_rewards_are_binary():
    result = run_experiment(seed=42, steps=200)

    assert all(x in (0, 1) for x in result["fixed_history"])
    assert all(x in (0, 1) for x in result["adaptive_history"])

@pytest.mark.parametrize("steps", [0, -1, -100])
def test_invalid_steps_are_rejected(steps):
    with pytest.raises(ValueError):
        run_experiment(seed=42, steps=steps)

def test_boolean_steps_are_rejected():
    with pytest.raises(ValueError):
        run_experiment(seed=42, steps=True)

import csv
import statistics
from pathlib import Path

from experiments import run_experiment

def evaluate_multiple_seeds(
    start_seed=1000,
    number_of_trials=100,
    steps=2000
):
    if number_of_trials <= 1:
        raise ValueError("number_of_trials must be greater than 1")

    if steps <= 0:
        raise ValueError("steps must be positive")

    results = []

    for seed in range(start_seed, start_seed + number_of_trials):
        result = run_experiment(seed=seed, steps=steps)

        change_point = steps // 2
        post_change_actions = result["adaptive_actions"][change_point:]

        # Proportion of post-change actions selecting B.
        b_selection_rate = (
            post_change_actions.count("B") / len(post_change_actions)
        )

        post_change_fixed_reward = sum(
            result["fixed_history"][change_point:]
        )

        post_change_adaptive_reward = sum(
            result["adaptive_history"][change_point:]
        )

        results.append({
            "seed": seed,
            "fixed_reward": result["fixed_reward"],
            "adaptive_reward": result["adaptive_reward"],
            "fixed_rate": result["fixed_rate"],
            "adaptive_rate": result["adaptive_rate"],
            "post_change_fixed_reward": post_change_fixed_reward,
            "post_change_adaptive_reward": post_change_adaptive_reward,
            "post_change_b_selection_rate": b_selection_rate,
        })

    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "experiment_001_results.csv"

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    fixed_rates = [row["fixed_rate"] for row in results]
    adaptive_rates = [row["adaptive_rate"] for row in results]

    fixed_post = [
        row["post_change_fixed_reward"] for row in results
    ]
    adaptive_post = [
        row["post_change_adaptive_reward"] for row in results
    ]

    b_selection = [
        row["post_change_b_selection_rate"] for row in results
    ]

    print("\nPROJECT SI - SCIENTIFIC EVALUATION")
    print("=" * 45)
    print("Trials:", number_of_trials)
    print("Steps per trial:", steps)

    print("\nOVERALL PERFORMANCE")
    print("Fixed mean rate:", statistics.mean(fixed_rates))
    print("Fixed standard deviation:", statistics.stdev(fixed_rates))
    print("Adaptive mean rate:", statistics.mean(adaptive_rates))
    print("Adaptive standard deviation:", statistics.stdev(adaptive_rates))

    print("\nPOST-CHANGE PERFORMANCE")
    print("Fixed mean reward:", statistics.mean(fixed_post))
    print("Adaptive mean reward:", statistics.mean(adaptive_post))
    print("Adaptive B-selection rate:", statistics.mean(b_selection))

    print("\nCSV saved to:", output_file)

    return results

if __name__ == "__main__":
    evaluate_multiple_seeds()
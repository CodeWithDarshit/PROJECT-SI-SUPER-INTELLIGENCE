
# import random

# def run_experiment(seed=42, steps=2000):
#     rng = random.Random(seed)

#     # Reward probabilities change halfway through.
#     environments = [
#         {"A": 0.8, "B": 0.2},
#         {"A": 0.2, "B": 0.8},
#     ]

#     fixed_total = 0
#     adaptive_total = 0

#     counts = {"A": 0, "B": 0}
#     rewards = {"A": 0, "B": 0}

#     adaptive_history = []

#     for t in range(steps):
#         phase = 0 if t < steps // 2 else 1
#         probabilities = environments[phase]

#         # Fixed agent always selects A.
#         fixed_action = "A"

#         fixed_reward = int(
#             rng.random() < probabilities[fixed_action]
#         )
#         fixed_total += fixed_reward

#         # Adaptive agent: initial exploration.
#         if t < 2:
#             adaptive_action = ["A", "B"][t]
#         else:
#             # Epsilon-greedy exploration.
#             if rng.random() < 0.10:
#                 adaptive_action = rng.choice(["A", "B"])
#             else:
#                 estimates = {
#                     action: (
#                         rewards[action] / counts[action]
#                     )
#                     for action in ["A", "B"]
#                 }

#                 adaptive_action = max(
#                     estimates, key=estimates.get
#                 )

#         adaptive_reward = int(
#             rng.random() < probabilities[adaptive_action]
#         )

#         counts[adaptive_action] += 1
#         rewards[adaptive_action] += adaptive_reward
#         adaptive_total += adaptive_reward

#         adaptive_history.append(adaptive_reward)

#     return {
#         "fixed_reward": fixed_total,
#         "adaptive_reward": adaptive_total,
#         "fixed_rate": fixed_total / steps,
#         "adaptive_rate": adaptive_total / steps,
#         "counts": counts,
#         "rewards": rewards,
#         "history": adaptive_history,
#     }

# if __name__ == "__main__":
#     result = run_experiment()

#     print("PROJECT SI - EXPERIMENT 001")
#     print("-" * 40)

#     print("Fixed Agent Reward:", result["fixed_reward"])
#     print("Adaptive Agent Reward:", result["adaptive_reward"])

#     print("Fixed Success Rate:", result["fixed_rate"])
#     print("Adaptive Success Rate:", result["adaptive_rate"])

#     print("Action Counts:", result["counts"])





import random


def run_experiment(seed=42, steps=2000):
    """
    Compare a fixed agent and an adaptive epsilon-greedy agent
    in a two-phase, non-stationary environment.
    """

    if not isinstance(steps, int) or isinstance(steps, bool) or steps <= 0:
        raise ValueError("steps must be a positive integer")

    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")

    fixed_rng = random.Random(f"{seed}:fixed")
    adaptive_rng = random.Random(f"{seed}:adaptive")

    environments = [
        {"A": 0.8, "B": 0.2},
        {"A": 0.2, "B": 0.8},
    ]

    fixed_total = 0
    adaptive_total = 0

    counts = {"A": 0, "B": 0}
    rewards = {"A": 0, "B": 0}

    fixed_history = []
    adaptive_history = []
    adaptive_actions = []

    epsilon = 0.10

    for t in range(steps):
        phase = 0 if t < steps // 2 else 1
        probabilities = environments[phase]

        # Fixed agent always chooses A.
        fixed_reward = int(
            fixed_rng.random() < probabilities["A"]
        )
        fixed_total += fixed_reward
        fixed_history.append(fixed_reward)

        # Adaptive agent explores both actions initially.
        if t == 0:
            adaptive_action = "A"
        elif t == 1:
            adaptive_action = "B"
        elif adaptive_rng.random() < epsilon:
            adaptive_action = adaptive_rng.choice(["A", "B"])
        else:
            estimates = {
                action: rewards[action] / counts[action]
                for action in ["A", "B"]
            }

            adaptive_action = max(
                estimates,
                key=estimates.get
            )

        adaptive_reward = int(
            adaptive_rng.random()
            < probabilities[adaptive_action]
        )

        counts[adaptive_action] += 1
        rewards[adaptive_action] += adaptive_reward

        adaptive_total += adaptive_reward
        adaptive_history.append(adaptive_reward)
        adaptive_actions.append(adaptive_action)

    return {
        "fixed_reward": fixed_total,
        "adaptive_reward": adaptive_total,
        "fixed_rate": fixed_total / steps,
        "adaptive_rate": adaptive_total / steps,
        "counts": counts,
        "rewards": rewards,
        "fixed_history": fixed_history,
        "adaptive_history": adaptive_history,
        "adaptive_actions": adaptive_actions,
    }


if __name__ == "__main__":
    result = run_experiment()

    print("PROJECT SI - EXPERIMENT 001")
    print("-" * 40)
    print("Fixed Reward:", result["fixed_reward"])
    print("Adaptive Reward:", result["adaptive_reward"])
    print("Fixed Rate:", result["fixed_rate"])
    print("Adaptive Rate:", result["adaptive_rate"])
    print("Action Counts:", result["counts"])

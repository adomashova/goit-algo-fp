"""
Завдання 7. Використання методу Монте-Карло.

Імітує велику кількість кидків двох кубиків, підраховує частоту кожної
можливої суми (2-12) та обчислює її ймовірність. Порівнює результат
з аналітичними ймовірностями.
"""

import random
from collections import Counter

import matplotlib.pyplot as plt

# Аналітичні (точні) ймовірності суми двох кубиків
ANALYTICAL_PROBABILITIES = {
    2: 1 / 36, 3: 2 / 36, 4: 3 / 36, 5: 4 / 36, 6: 5 / 36,
    7: 6 / 36, 8: 5 / 36, 9: 4 / 36, 10: 3 / 36, 11: 2 / 36, 12: 1 / 36,
}


def simulate_dice_rolls(num_rolls: int, seed: int = 42) -> Counter:
    """
    Імітує num_rolls кидків двох кубиків і повертає Counter із частотою
    кожної суми (2-12).
    """
    rng = random.Random(seed)
    sums_counter = Counter()

    for _ in range(num_rolls):
        die1 = rng.randint(1, 6)
        die2 = rng.randint(1, 6)
        sums_counter[die1 + die2] += 1

    return sums_counter


def compute_probabilities(sums_counter: Counter, num_rolls: int) -> dict:
    """Обчислює ймовірність кожної суми на основі підрахованих частот."""
    return {
        s: sums_counter.get(s, 0) / num_rolls
        for s in range(2, 13)
    }


def print_comparison_table(mc_probabilities: dict, num_rolls: int):
    print(f"{'Сума':>6} | {'Монте-Карло':>14} | {'Аналітично':>14} | {'Різниця':>10}")
    print("-" * 52)
    for s in range(2, 13):
        mc_p = mc_probabilities[s]
        an_p = ANALYTICAL_PROBABILITIES[s]
        diff = abs(mc_p - an_p)
        print(f"{s:>6} | {mc_p * 100:>12.2f}% | {an_p * 100:>12.2f}% | {diff * 100:>9.3f}%")


def plot_comparison(mc_probabilities: dict, save_path: str):
    sums = list(range(2, 13))
    mc_values = [mc_probabilities[s] * 100 for s in sums]
    analytical_values = [ANALYTICAL_PROBABILITIES[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([i - width / 2 for i in x], mc_values, width, label="Монте-Карло", color="#4C72B0")
    ax.bar([i + width / 2 for i in x], analytical_values, width, label="Аналітично", color="#DD8452")

    ax.set_xticks(list(x))
    ax.set_xticklabels(sums)
    ax.set_xlabel("Сума на кубиках")
    ax.set_ylabel("Ймовірність, %")
    ax.set_title("Порівняння ймовірностей: метод Монте-Карло vs аналітичний розрахунок")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    fig.savefig(save_path, dpi=120, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    num_rolls = 1_000_000

    sums_counter = simulate_dice_rolls(num_rolls)
    mc_probabilities = compute_probabilities(sums_counter, num_rolls)

    print(f"Кількість симуляцій: {num_rolls}\n")
    print_comparison_table(mc_probabilities, num_rolls)

    plot_comparison(mc_probabilities, save_path="dice_probabilities.png")
    print("\nЗбережено графік: dice_probabilities.png")

    max_diff = max(
        abs(mc_probabilities[s] - ANALYTICAL_PROBABILITIES[s]) for s in range(2, 13)
    )
    print(f"\nМаксимальне відхилення від аналітичного значення: {max_diff * 100:.3f}%")

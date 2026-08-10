"""
Завдання 6. Жадібні алгоритми та динамічне програмування.

Задача вибору їжі з максимальною сумарною калорійністю в межах бюджету
(варіант задачі про рюкзак 0/1).

1. greedy_algorithm      — жадібний алгоритм: обирає страви за спаданням
                            співвідношення калорії/вартість, поки вистачає
                            бюджету.
2. dynamic_programming   — точний розв'язок методом динамічного
                            програмування (0/1 knapsack).
"""

items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: dict, budget: int) -> dict:
    """
    Жадібний алгоритм: сортує страви за спаданням співвідношення
    калорії/вартість і бере кожну страву, поки дозволяє бюджет.

    Складність: O(n log n) — домінує сортування.

    Повертає обрані страви та підсумкову інформацію.
    """
    # Сортуємо страви за спаданням "калорійності на гривню"
    sorted_items = sorted(
        items.items(),
        key=lambda kv: kv[1]["calories"] / kv[1]["cost"],
        reverse=True
    )

    selected = {}
    remaining_budget = budget
    total_calories = 0

    for name, info in sorted_items:
        if info["cost"] <= remaining_budget:
            selected[name] = info
            remaining_budget -= info["cost"]
            total_calories += info["calories"]

    return {
        "selected_items": list(selected.keys()),
        "total_cost": budget - remaining_budget,
        "total_calories": total_calories,
    }


def dynamic_programming(items: dict, budget: int) -> dict:
    """
    Точний розв'язок задачі 0/1 knapsack методом динамічного програмування:
    для кожного бюджету від 0 до budget обчислюємо максимальну можливу
    калорійність.

    Складність: O(n * budget) за часом та пам'яттю.
    """
    names = list(items.keys())
    n = len(names)

    # dp[i][b] — максимальна калорійність, використовуючи перші i страв
    # у межах бюджету b
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]  # не беремо страву i
            if cost <= b:
                dp[i][b] = max(dp[i][b], dp[i - 1][b - cost] + calories)

    # Відновлення переліку обраних страв
    selected = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            selected.append(name)
            b -= items[name]["cost"]

    selected.reverse()
    total_cost = sum(items[name]["cost"] for name in selected)

    return {
        "selected_items": selected,
        "total_cost": total_cost,
        "total_calories": dp[n][budget],
    }


if __name__ == "__main__":
    budget = 100

    print(f"Бюджет: {budget}\n")

    greedy_result = greedy_algorithm(items, budget)
    print("=== Жадібний алгоритм ===")
    print("Обрані страви:", greedy_result["selected_items"])
    print("Витрачено:", greedy_result["total_cost"])
    print("Сумарна калорійність:", greedy_result["total_calories"])

    dp_result = dynamic_programming(items, budget)
    print("\n=== Динамічне програмування ===")
    print("Обрані страви:", dp_result["selected_items"])
    print("Витрачено:", dp_result["total_cost"])
    print("Сумарна калорійність:", dp_result["total_calories"])

    print("\n=== Порівняння ===")
    print(f"Жадібний:  {greedy_result['total_calories']} ккал за {greedy_result['total_cost']} грн")
    print(f"ДП:        {dp_result['total_calories']} ккал за {dp_result['total_cost']} грн")

    if dp_result["total_calories"] >= greedy_result["total_calories"]:
        print("\nДП дає результат не гірший за жадібний (як і очікується — "
              "ДП завжди знаходить оптимум).")

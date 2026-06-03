# Дані про страви: назва -> {вартість, калорійність}
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    """Жадібний вибір за спаданням calories/cost. Повертає (страви, калорії, вартість)."""
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True,
    )

    chosen = []
    total_calories = 0
    total_cost = 0

    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            chosen.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return chosen, total_calories, total_cost


def dynamic_programming(items, budget):
    """0/1 Knapsack: dp[i][b] - макс калорій з перших i страв за бюджету b. Оптимум."""
    names = list(items)
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = items[names[i - 1]]["cost"]
        calories = items[names[i - 1]]["calories"]

        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]  # не беремо страву i
            if cost <= b:            # беремо, якщо вміщується і це вигідніше
                dp[i][b] = max(dp[i][b], dp[i - 1][b - cost] + calories)

    # відновлення набору: страву взято, якщо значення dp змінилось
    chosen = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            chosen.append(name)
            b -= items[name]["cost"]

    chosen.reverse()
    total_calories = dp[n][budget]
    total_cost = sum(items[name]["cost"] for name in chosen)

    return chosen, total_calories, total_cost


def print_result(title, chosen, calories, cost, budget):
    """Акуратний вивід результату одного алгоритму."""
    print(f"{title}:")
    print(f"  Страви: {chosen}")
    print(f"  Сумарна калорійність: {calories}")
    print(f"  Сумарна вартість: {cost} (бюджет {budget})\n")


def main():
    import sys

    # бюджет можна передати першим аргументом, інакше - 100
    budget = int(sys.argv[1]) if len(sys.argv) > 1 else 100

    print(f"Бюджет: {budget}\n")

    greedy_chosen, greedy_cal, greedy_cost = greedy_algorithm(items, budget)
    print_result("Жадібний алгоритм", greedy_chosen, greedy_cal, greedy_cost, budget)

    dp_chosen, dp_cal, dp_cost = dynamic_programming(items, budget)
    print_result("Динамічне програмування (оптимум)", dp_chosen, dp_cal, dp_cost, budget)

    # порівняння: DP гарантує максимум, жадібний - не завжди
    if dp_cal > greedy_cal:
        print(f"DP набрав на {dp_cal - greedy_cal} калорій більше за жадібний (оптимальніше).")
    elif dp_cal == greedy_cal:
        print("Цього разу жадібний алгоритм дав той самий результат, що й оптимальний.")


if __name__ == "__main__":
    main()

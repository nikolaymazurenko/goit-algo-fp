import random
from collections import defaultdict

import matplotlib.pyplot as plt
import pandas as pd


# Кількість комбінацій для кожної суми двох кубиків (усього 36 рівноймовірних)
THEORETICAL_COMBINATIONS = {
    2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
    8: 5, 9: 4, 10: 3, 11: 2, 12: 1,
}
TOTAL_COMBINATIONS = 36  # 6 * 6


def monte_carlo_dice(num_rolls):
    """Кидає два кубики num_rolls разів і рахує частоту кожної суми (2..12)."""
    counts = defaultdict(int)

    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        counts[total] += 1

    return counts


def build_table(counts, num_rolls):
    """Формує таблицю порівняння емпіричних та теоретичних імовірностей."""
    rows = []

    for total in range(2, 13):
        empirical = counts[total] / num_rolls * 100
        theoretical = THEORETICAL_COMBINATIONS[total] / TOTAL_COMBINATIONS * 100

        rows.append({
            "Сума": total,
            "Монте-Карло (%)": round(empirical, 2),
            "Теоретична (%)": round(theoretical, 2),
            "Відхилення (%)": round(abs(empirical - theoretical), 2),
        })

    return pd.DataFrame(rows)


def plot_comparison(df):
    """Стовпчиковий графік: емпіричні vs теоретичні ймовірності."""
    sums = df["Сума"]
    width = 0.4

    plt.figure(figsize=(10, 6))
    plt.bar(sums - width / 2, df["Монте-Карло (%)"], width, label="Монте-Карло", color="skyblue")
    plt.bar(sums + width / 2, df["Теоретична (%)"], width, label="Теоретична", color="salmon")

    plt.xlabel("Сума на двох кубиках")
    plt.ylabel("Імовірність (%)")
    plt.title("Імовірності сум при киданні двох кубиків (Монте-Карло vs теорія)")
    plt.xticks(sums)
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.show()


def print_conclusions(df):
    """Висновки на основі отриманих результатів."""
    max_dev = df["Відхилення (%)"].max()

    print("\n" + "=" * 55)
    print("ВИСНОВКИ")
    print("=" * 55)
    print("- Сума 7 має найбільшу ймовірність (6/36 = 16.67%), бо для неї")
    print("  існує найбільше комбінацій: (1,6)(2,5)(3,4)(4,3)(5,2)(6,1).")
    print("- Суми 2 і 12 найрідші (1/36 = 2.78%) - лише по одній комбінації:")
    print("  (1,1) та (6,6) відповідно.")
    print(f"- Найбільше відхилення Монте-Карло від теорії: {max_dev}% - воно мале,")
    print("  бо це випадковий експеримент (статистичний шум).")
    print("- Чим більше кидків, тим менша похибка: емпіричні ймовірності")
    print("  наближаються до теоретичних - це Закон великих чисел.")


def main():
    import sys

    # кількість кидків можна передати аргументом, інакше - 1 000 000
    num_rolls = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000

    print(f"Кількість кидків: {num_rolls}\n")

    counts = monte_carlo_dice(num_rolls)
    df = build_table(counts, num_rolls)

    print(df.to_string(index=False))

    print_conclusions(df)
    plot_comparison(df)


if __name__ == "__main__":
    main()

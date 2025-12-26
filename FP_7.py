import random
import matplotlib.pyplot as plt
import pandas as pd


def monte_carlo_dice_simulation(num_simulations=100000):
    """
    Симулює кидання двох кубиків методом Монте-Карло.
    
    Args:
        num_simulations: Кількість симуляцій кидків
    
    Returns:
        Словник з кількістю випадань кожної суми
    """
    # Словник для підрахунку сум
    sum_counts = {i: 0 for i in range(2, 13)}
    
    # Симуляція кидків
    for _ in range(num_simulations):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        sum_counts[total] += 1
    
    return sum_counts


def calculate_probabilities(sum_counts, num_simulations):
    """
    Обчислює ймовірності для кожної суми.
    
    Args:
        sum_counts: Словник з кількістю випадань
        num_simulations: Загальна кількість симуляцій
    
    Returns:
        Словник з ймовірностями у відсотках
    """
    probabilities = {}
    for sum_value, count in sum_counts.items():
        probabilities[sum_value] = (count / num_simulations) * 100
    
    return probabilities


def get_analytical_probabilities():
    """
    Повертає теоретичні (аналітичні) ймовірності для кидання двох кубиків.
    
    Returns:
        Словник з аналітичними ймовірностями
    """
    # Кількість комбінацій для кожної суми
    combinations = {
        2: 1,   # (1,1)
        3: 2,   # (1,2), (2,1)
        4: 3,   # (1,3), (2,2), (3,1)
        5: 4,   # (1,4), (2,3), (3,2), (4,1)
        6: 5,   # (1,5), (2,4), (3,3), (4,2), (5,1)
        7: 6,   # (1,6), (2,5), (3,4), (4,3), (5,2), (6,1)
        8: 5,   # (2,6), (3,5), (4,4), (5,3), (6,2)
        9: 4,   # (3,6), (4,5), (5,4), (6,3)
        10: 3,  # (4,6), (5,5), (6,4)
        11: 2,  # (5,6), (6,5)
        12: 1   # (6,6)
    }
    
    total_combinations = 36
    probabilities = {}
    
    for sum_value, count in combinations.items():
        probabilities[sum_value] = (count / total_combinations) * 100
    
    return probabilities


def create_comparison_table(monte_carlo_probs, analytical_probs):
    """
    Створює таблицю порівняння результатів Монте-Карло та аналітичних розрахунків.
    
    Args:
        monte_carlo_probs: Ймовірності з симуляції
        analytical_probs: Аналітичні ймовірності
    
    Returns:
        DataFrame з результатами
    """
    data = []
    for sum_value in range(2, 13):
        mc_prob = monte_carlo_probs[sum_value]
        anal_prob = analytical_probs[sum_value]
        difference = abs(mc_prob - anal_prob)
        
        data.append({
            'Сума': sum_value,
            'Монте-Карло (%)': f"{mc_prob:.2f}",
            'Аналітична (%)': f"{anal_prob:.2f}",
            'Різниця (%)': f"{difference:.2f}"
        })
    
    return pd.DataFrame(data)


def plot_comparison(monte_carlo_probs, analytical_probs):
    """
    Створює графік порівняння ймовірностей.
    
    Args:
        monte_carlo_probs: Ймовірності з симуляції
        analytical_probs: Аналітичні ймовірності
    """
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] for s in sums]
    analytical_values = [analytical_probs[s] for s in sums]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Графік 1: Стовпчикова діаграма
    x = range(len(sums))
    width = 0.35
    
    ax1.bar([i - width/2 for i in x], mc_values, width, 
            label='Монте-Карло', alpha=0.8, color='skyblue')
    ax1.bar([i + width/2 for i in x], analytical_values, width, 
            label='Аналітична', alpha=0.8, color='lightcoral')
    
    ax1.set_xlabel('Сума', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Ймовірність (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Порівняння ймовірностей: Монте-Карло vs Аналітика', 
                  fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(sums)
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    # Графік 2: Лінійний графік
    ax2.plot(sums, mc_values, marker='o', linewidth=2, 
             markersize=8, label='Монте-Карло', color='blue')
    ax2.plot(sums, analytical_values, marker='s', linewidth=2, 
             markersize=8, label='Аналітична', color='red', linestyle='--')
    
    ax2.set_xlabel('Сума', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Ймовірність (%)', fontsize=12, fontweight='bold')
    ax2.set_title('Розподіл ймовірностей при киданні двох кубиків', 
                  fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()


def calculate_statistics(monte_carlo_probs, analytical_probs):
    """
    Обчислює статистичні показники точності симуляції.
    
    Args:
        monte_carlo_probs: Ймовірності з симуляції
        analytical_probs: Аналітичні ймовірності
    
    Returns:
        Словник зі статистичними показниками
    """
    differences = []
    for sum_value in range(2, 13):
        diff = abs(monte_carlo_probs[sum_value] - analytical_probs[sum_value])
        differences.append(diff)
    
    return {
        'max_difference': max(differences),
        'min_difference': min(differences),
        'avg_difference': sum(differences) / len(differences),
        'total_difference': sum(differences)
    }


def main():
    """Головна функція програми"""
    print("="*70)
    print("Метод Монте-Карло: Симуляція кидання двох кубиків")
    print("="*70)
    
    # Кількість симуляцій
    num_simulations = 1000000
    print(f"\nКількість симуляцій: {num_simulations:,}")
    print("-"*70)
    
    # Запускаємо симуляцію
    print("\n⏳ Виконується симуляція...")
    sum_counts = monte_carlo_dice_simulation(num_simulations)
    
    # Обчислюємо ймовірності
    monte_carlo_probs = calculate_probabilities(sum_counts, num_simulations)
    analytical_probs = get_analytical_probabilities()
    
    # Створюємо таблицю порівняння
    print("\n" + "="*70)
    print("ТАБЛИЦЯ ЙМОВІРНОСТЕЙ")
    print("="*70)
    comparison_df = create_comparison_table(monte_carlo_probs, analytical_probs)
    print(comparison_df.to_string(index=False))
    print("="*70)
    
    # Обчислюємо статистику
    stats = calculate_statistics(monte_carlo_probs, analytical_probs)
    
    print("\n" + "="*70)
    print("СТАТИСТИЧНИЙ АНАЛІЗ")
    print("="*70)
    print(f"Максимальна різниця:  {stats['max_difference']:.4f}%")
    print(f"Мінімальна різниця:   {stats['min_difference']:.4f}%")
    print(f"Середня різниця:      {stats['avg_difference']:.4f}%")
    print(f"Сумарна різниця:      {stats['total_difference']:.4f}%")
    print("="*70)
    
    # Висновки
    print("\n" + "="*70)
    print("ВИСНОВКИ")
    print("="*70)
    print(f"✅ Симуляцію методом Монте-Карло виконано успішно!")
    print(f"✅ Кількість кидків: {num_simulations:,}")
    print(f"✅ Середня похибка: {stats['avg_difference']:.4f}%")
    print()
    
    if stats['avg_difference'] < 0.1:
        print("🎯 ВІДМІННА точність! Результати Монте-Карло майже ідентичні")
        print("   аналітичним розрахункам.")
    elif stats['avg_difference'] < 0.5:
        print("✅ ВИСОКА точність! Результати Монте-Карло дуже близькі до")
        print("   аналітичних розрахунків.")
    else:
        print("⚠️  Є невелика різниця. Рекомендується збільшити кількість симуляцій.")
    
    print()
    print("📊 Найбільш ймовірна сума: 7 (16.67%)")
    print("📊 Найменш ймовірні суми: 2 та 12 (по 2.78%)")
    print()
    print("Розподіл симетричний відносно суми 7, що підтверджує")
    print("правильність як аналітичних розрахунків, так і симуляції.")
    print("="*70)
    
    # Створюємо графік
    print("\n📈 Створюємо графік порівняння...")
    plot_comparison(monte_carlo_probs, analytical_probs)
    
    print("\n" + "="*70)
    print("✅ Програму виконано успішно!")
    print("="*70)


if __name__ == "__main__":
    main()

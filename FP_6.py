def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм для вибору страв з максимальною калорійністю.
    Вибирає страви на основі співвідношення калорій до вартості.
    
    Args:
        items: Словник страв з вартістю та калорійністю
        budget: Доступний бюджет
    
    Returns:
        Список обраних страв
    """
    # Обчислюємо співвідношення калорій до вартості для кожної страви
    items_ratio = []
    for name, info in items.items():
        ratio = info["calories"] / info["cost"]
        items_ratio.append((name, info["cost"], info["calories"], ratio))
    
    # Сортуємо страви за співвідношенням (від більшого до меншого)
    items_ratio.sort(key=lambda x: x[3], reverse=True)
    
    # Вибираємо страви, поки не вичерпаємо бюджет
    selected_items = []
    total_cost = 0
    total_calories = 0
    
    for name, cost, calories, ratio in items_ratio:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories
    
    return selected_items, total_cost, total_calories


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування для вибору страв з максимальною калорійністю.
    Розв'язує задачу рюкзака (knapsack problem) для знаходження оптимального набору.
    
    Args:
        items: Словник страв з вартістю та калорійністю
        budget: Доступний бюджет
    
    Returns:
        Список обраних страв
    """
    # Перетворюємо словник у список для зручності
    item_list = [(name, info["cost"], info["calories"]) 
                 for name, info in items.items()]
    n = len(item_list)
    
    # Створюємо таблицю для динамічного програмування
    # dp[i][w] = максимальна калорійність для перших i страв з бюджетом w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    
    # Заповнюємо таблицю
    for i in range(1, n + 1):
        name, cost, calories = item_list[i - 1]
        for w in range(budget + 1):
            # Варіант 1: не беремо i-ту страву
            dp[i][w] = dp[i - 1][w]
            
            # Варіант 2: беремо i-ту страву (якщо вистачає бюджету)
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)
    
    # Відновлюємо набір страв
    selected_items = []
    w = budget
    total_cost = 0
    total_calories = dp[n][budget]
    
    for i in range(n, 0, -1):
        # Якщо калорійність змінилася, значить ми взяли цю страву
        if dp[i][w] != dp[i - 1][w]:
            name, cost, calories = item_list[i - 1]
            selected_items.append(name)
            w -= cost
            total_cost += cost
    
    selected_items.reverse()  # Повертаємо у правильному порядку
    
    return selected_items, total_cost, total_calories


def print_results(method_name, items_dict, selected_items, total_cost, total_calories, budget):
    """
    Виводить результати роботи алгоритму.
    
    Args:
        method_name: Назва методу
        items_dict: Словник всіх страв
        selected_items: Список обраних страв
        total_cost: Загальна вартість
        total_calories: Загальна калорійність
        budget: Бюджет
    """
    print(f"\n{'='*70}")
    print(f"{method_name}")
    print(f"{'='*70}")
    print(f"Бюджет: {budget}")
    print(f"\nОбрані страви:")
    print("-"*70)
    
    for item in selected_items:
        info = items_dict[item]
        ratio = info["calories"] / info["cost"]
        print(f"  • {item:15} - Вартість: {info['cost']:3}, "
              f"Калорії: {info['calories']:3}, "
              f"Співвідношення: {ratio:.2f}")
    
    print("-"*70)
    print(f"Загальна вартість:     {total_cost}")
    print(f"Загальна калорійність: {total_calories}")
    print(f"Залишок бюджету:       {budget - total_cost}")
    print(f"{'='*70}")


def compare_results(greedy_result, dp_result):
    """
    Порівнює результати двох алгоритмів.
    """
    print(f"\n{'='*70}")
    print("ПОРІВНЯННЯ РЕЗУЛЬТАТІВ")
    print(f"{'='*70}")
    
    greedy_items, greedy_cost, greedy_calories = greedy_result
    dp_items, dp_cost, dp_calories = dp_result
    
    print(f"\n{'Метод':<30} {'Калорії':<15} {'Вартість':<15} {'Страв'}")
    print("-"*70)
    print(f"{'Жадібний алгоритм':<30} {greedy_calories:<15} {greedy_cost:<15} {len(greedy_items)}")
    print(f"{'Динамічне програмування':<30} {dp_calories:<15} {dp_cost:<15} {len(dp_items)}")
    print("-"*70)
    
    if dp_calories > greedy_calories:
        diff = dp_calories - greedy_calories
        percent = (diff / greedy_calories * 100) if greedy_calories > 0 else 0
        print(f"\n✅ Динамічне програмування знайшло кращий результат!")
        print(f"   Різниця: +{diff} калорій ({percent:.1f}%)")
    elif greedy_calories > dp_calories:
        print(f"\n⚠️  Жадібний алгоритм дав кращий результат (неочікувано)")
    else:
        print(f"\n✅ Обидва методи дали однаковий результат!")
    
    print(f"{'='*70}")


def main():
    """Головна функція програми"""
    print("="*70)
    print("Задача вибору їжі: Жадібний алгоритм vs Динамічне програмування")
    print("="*70)
    
    # Дані про страви
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    
    # Виводимо доступні страви
    print("\nДоступні страви:")
    print("-"*70)
    for name, info in items.items():
        ratio = info["calories"] / info["cost"]
        print(f"  • {name:15} - Вартість: {info['cost']:3}, "
              f"Калорії: {info['calories']:3}, "
              f"Співвідношення: {ratio:.2f}")
    print("="*70)
    
    # Встановлюємо бюджет
    budget = 100
    
    # Жадібний алгоритм
    greedy_result = greedy_algorithm(items, budget)
    print_results("ЖАДІБНИЙ АЛГОРИТМ", items, *greedy_result, budget)
    
    # Динамічне програмування
    dp_result = dynamic_programming(items, budget)
    print_results("ДИНАМІЧНЕ ПРОГРАМУВАННЯ", items, *dp_result, budget)
    
    # Порівняння результатів
    compare_results(greedy_result, dp_result)
    
    # Додатковий тест з іншим бюджетом
    print(f"\n{'='*70}")
    print("ДОДАТКОВИЙ ТЕСТ (бюджет = 150)")
    print(f"{'='*70}")
    
    budget2 = 150
    greedy_result2 = greedy_algorithm(items, budget2)
    dp_result2 = dynamic_programming(items, budget2)
    
    print_results("ЖАДІБНИЙ АЛГОРИТМ", items, *greedy_result2, budget2)
    print_results("ДИНАМІЧНЕ ПРОГРАМУВАННЯ", items, *dp_result2, budget2)
    compare_results(greedy_result2, dp_result2)
    
    print("\n" + "="*70)
    print("✅ Виконання завершено!")
    print("="*70)
    print("\n📚 Висновки:")
    print("-"*70)
    print("Жадібний алгоритм:")
    print("  • Швидкий (O(n log n))")
    print("  • Не завжди знаходить оптимальне рішення")
    print("  • Вибирає на основі локально кращого вибору")
    print()
    print("Динамічне програмування:")
    print("  • Повільніший (O(n * budget))")
    print("  • ЗАВЖДИ знаходить оптимальне рішення")
    print("  • Розглядає всі можливі комбінації")
    print("="*70)


if __name__ == "__main__":
    main()

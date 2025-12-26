import turtle

def draw_pifagor_tree(branch_len, level, t):
    """
    Рекурсивна функція для малювання дерева.
    :param branch_len: довжина поточної гілки
    :param level: глибина рекурсії
    :param t: об'єкт черепашки
    """
    if level > 0:
        # Малюємо основну гілку
        t.forward(branch_len)
        
        # Зберігаємо поточну позицію та кут для правої гілки
        t.right(30)
        draw_pifagor_tree(branch_len * 0.75, level - 1, t)
        
        # Повертаємося до лівої гілки
        t.left(60)
        draw_pifagor_tree(branch_len * 0.75, level - 1, t)
        
        # Повертаємо черепашку у вихідний кут і позицію
        t.right(30)
        t.backward(branch_len)

def main():
    # Запитуємо рівень рекурсії у користувача
    try:
        recursion_level = int(input("Введіть рівень рекурсії (рекомендовано від 1 до 10): "))
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    # Налаштування екрану
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Фрактал: Дерево Піфагора")

    # Налаштування черепашки
    t = turtle.Turtle()
    t.speed(0)  # Найшвидша швидкість малювання
    t.color("brown")
    t.left(90)  # Повертаємо вгору, щоб дерево росло знизу вгору
    t.up()
    t.goto(0, -200)  # Початкова точка внизу екрану
    t.down()

    # Виклик функції
    draw_pifagor_tree(100, recursion_level, t)

    print("Малювання завершено!")
    screen.mainloop()

if __name__ == "__main__":
    main()
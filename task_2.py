import turtle


def pythagoras_tree(t, length, level):
    """Рекурсивно малює дерево Піфагора: гілка + дві менші під кутом 45 (base: level==0)."""
    if level == 0:
        return

    t.forward(length)

    t.left(45)  # ліва гілка
    pythagoras_tree(t, length * 0.7, level - 1)

    t.right(90)  # права гілка
    pythagoras_tree(t, length * 0.7, level - 1)

    t.left(45)  # повертаємо напрямок і позицію назад
    t.backward(length)


def draw_pythagoras_tree(level, length=100):
    """Готує вікно та черепашку і запускає малювання дерева."""
    screen = turtle.Screen()
    screen.title(f"Дерево Піфагора (рівень рекурсії {level})")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("forest green")
    t.left(90)  # спрямовуємо черепашку вгору
    t.penup()
    t.goto(0, -250)  # починаємо знизу, щоб дерево росло вгору
    t.pendown()

    pythagoras_tree(t, length, level)

    t.hideturtle()
    screen.mainloop()


def main():
    try:
        level = int(input("Введіть рівень рекурсії: "))

        if level < 0:
            print("Рівень рекурсії має бути невід'ємним числом.")
            return

        draw_pythagoras_tree(level)

    except ValueError:
        print("Помилка: потрібно ввести ціле число.")


if __name__ == "__main__":
    main()

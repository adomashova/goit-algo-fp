"""
Завдання 2. Рекурсія. Фрактал "дерево Піфагора".

Будує фрактал за допомогою рекурсії. Рівень рекурсії задає користувач.
"""

import math
import matplotlib.pyplot as plt


def draw_pythagoras_tree_matplotlib(ax, x, y, length, angle, depth, max_depth):
    """
    Рекурсивно малює дерево Піфагора у вигляді відрізків (гілок) через matplotlib.

    x, y     — координати основи поточної гілки
    length   — довжина поточної гілки
    angle    — кут нахилу поточної гілки (в радіанах)
    depth    — поточна глибина рекурсії
    max_depth — рівень рекурсії, заданий користувачем
    """
    if depth == 0:
        return

    x_end = x + length * math.cos(angle)
    y_end = y + length * math.sin(angle)

    # Колір гілки залежить від глибини: стовбур темніший, листя світліші
    shade = depth / max_depth
    color = (0.3, 0.15 + 0.5 * (1 - shade), 0.1)

    linewidth = max(0.5, depth * 0.6)
    ax.plot([x, x_end], [y, y_end], color=color, linewidth=linewidth)

    # Новий розмір гілки зменшується (для класичного дерева Піфагора
    # використовуємо коефіцієнт 1/sqrt(2), кут розгалуження 45 градусів)
    new_length = length / math.sqrt(2)

    draw_pythagoras_tree_matplotlib(
        ax, x_end, y_end, new_length, angle + math.pi / 4, depth - 1, max_depth
    )
    draw_pythagoras_tree_matplotlib(
        ax, x_end, y_end, new_length, angle - math.pi / 4, depth - 1, max_depth
    )


def build_pythagoras_tree(recursion_level: int, save_path: str = "pythagoras_tree.png"):
    """Будує та зберігає зображення дерева Піфагора для заданого рівня рекурсії."""
    fig, ax = plt.subplots(figsize=(8, 8))

    draw_pythagoras_tree_matplotlib(
        ax, x=0, y=0, length=100, angle=math.pi / 2,
        depth=recursion_level, max_depth=recursion_level
    )

    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Дерево Піфагора (рівень рекурсії = {recursion_level})")

    fig.savefig(save_path, dpi=120, bbox_inches="tight")
    plt.close(fig)
    print(f"Збережено зображення: {save_path}")


def draw_pythagoras_tree_turtle(t, length, angle, depth):
    """
    Альтернативна реалізація через turtle-графіку (для локального інтерактивного
    запуску, якщо доступне графічне вікно).
    """
    if depth == 0:
        return

    t.forward(length)
    t.left(angle)
    draw_pythagoras_tree_turtle(t, length / math.sqrt(2), angle, depth - 1)
    t.right(angle * 2)
    draw_pythagoras_tree_turtle(t, length / math.sqrt(2), angle, depth - 1)
    t.left(angle)
    t.backward(length)


def run_turtle_version(recursion_level: int):
    """Запускає інтерактивну версію на turtle (потребує графічного дисплея)."""
    import turtle  # локальний імпорт: не всі середовища мають tkinter/дисплей

    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    t = turtle.Turtle()
    t.speed(0)
    t.left(90)
    t.up()
    t.goto(0, -300)
    t.down()

    draw_pythagoras_tree_turtle(t, 100, 45, recursion_level)

    screen.exitonclick()


if __name__ == "__main__":
    try:
        level = int(input("Введіть рівень рекурсії дерева Піфагора (наприклад, 7-10): "))
    except (ValueError, EOFError):
        level = 8
        print(f"Некоректне або відсутнє введення, використано рівень за замовчуванням: {level}")

    build_pythagoras_tree(level)

    # Розкоментуйте нижче, щоб запустити інтерактивну turtle-версію
    # (потребує графічного дисплея, не працює в headless-середовищі):
    # run_turtle_version(level)

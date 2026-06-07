import copy

import matplotlib.pyplot as plt
import networkx as nx


def matrix_to_adj_list(matrix):
    adj_list = {}
    for i in range(len(matrix)):
        adj_list[i] = []
        for j in range(len(matrix[i])):
            if matrix[i][j] == 1:
                adj_list[i].append(j)
    return adj_list


def color_planar_graph(adj_list):
    colors = {}
    nodes = list(adj_list.keys())

    while len(colors) < len(nodes):
        best_node = None
        max_sat = -1
        max_deg = -1

        for node in nodes:
            if node in colors:
                continue

            neighbor_colors = {
                colors[neighbor] for neighbor in adj_list[node] if neighbor in colors
            }
            sat_degree = len(neighbor_colors)

            uncolored_degree = sum(
                1 for neighbor in adj_list[node] if neighbor not in colors
            )

            if (sat_degree > max_sat) or (
                sat_degree == max_sat and uncolored_degree > max_deg
            ):
                max_sat = sat_degree
                max_deg = uncolored_degree
                best_node = node

        used_colors = {
            colors[neighbor] for neighbor in adj_list[best_node] if neighbor in colors
        }
        color = 0
        while color in used_colors:
            color += 1
        colors[best_node] = color

    return colors


PRESETS = [
    {
        "name": "Университетские экзамены",
        "subjects": [
            "Математика",
            "Физика",
            "Информатика",
            "История",
            "Литература",
            "Английский",
        ],
        "matrix": [
            [0, 1, 1, 0, 0, 1],
            [1, 0, 1, 0, 0, 0],
            [1, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 1],
            [0, 0, 0, 1, 0, 1],
            [1, 0, 0, 1, 1, 0],
        ],
    },
    {
        "name": "Доклады на IT-конференции (пересечение аудиторий)",
        "subjects": [
            "Backend",
            "Frontend",
            "DevOps",
            "AI/ML",
            "Дизайн",
            "Управление",
            "QA",
        ],
        "matrix": [
            [0, 1, 1, 0, 0, 0, 1],
            [1, 0, 0, 0, 1, 0, 1],
            [1, 0, 0, 1, 0, 1, 0],
            [0, 0, 1, 0, 0, 1, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 0, 1, 1, 1, 0, 0],
            [1, 1, 0, 0, 0, 0, 0],
        ],
    },
    {
        "name": "Спортивные соревнования (общие спортсмены)",
        "subjects": [
            "Бег 100м",
            "Прыжки в длину",
            "Эстафета",
            "Метание копья",
            "Плавание",
        ],
        "matrix": [
            [0, 1, 1, 0, 0],
            [1, 0, 1, 1, 0],
            [1, 1, 0, 0, 1],
            [0, 1, 0, 0, 0],
            [0, 0, 1, 0, 0],
        ],
    },
]


def parse_matrix_text(text: str):
    matrix = []
    clean_text = text.replace(",", " ").replace("[", " ").replace("]", " ")
    for line in clean_text.split("\n"):
        line = line.strip()
        if not line:
            continue
        tokens = line.split()
        if len(tokens) == 1 and len(tokens[0]) > 1:
            row = [int(c) for c in tokens[0]]
        else:
            row = [int(x) for x in tokens]
        if row:
            matrix.append(row)
    return matrix


def solve_and_visualize(subjects, matrix, title="Расписание"):
    adj_list = matrix_to_adj_list(matrix)
    colors = color_planar_graph(adj_list)

    schedule = {}
    for node_index, color in colors.items():
        if color not in schedule:
            schedule[color] = []
        schedule[color].append(subjects[node_index])

    print("\n" + "=" * 40)
    print(f"  РЕЗУЛЬТАТ: {title.upper()}")
    print("=" * 40)
    for day_id in sorted(schedule.keys()):
        print(f"СЛОТ / ДЕНЬ {day_id + 1}:")
        for exam in schedule[day_id]:
            print(f"  • {exam}")
        print("-" * 40)

    G = nx.Graph(adj_list)
    labels = {i: subjects[i] for i in G.nodes()}

    palette = [
        "#FF6B6B",
        "#4ECDC4",
        "#FFE66D",
        "#1A535C",
        "#F7FFF7",
        "#FF9F1C",
        "#B565A7",
    ]
    colors_for_plot = [palette[colors[node] % len(palette)] for node in G.nodes()]

    plt.figure(figsize=(9, 6))
    pos = nx.circular_layout(G)

    nx.draw(
        G,
        pos,
        labels=labels,
        with_labels=True,
        node_color=colors_for_plot,
        node_size=3500,
        font_weight="bold",
        font_color="black",
        font_size=9,
        edgecolors="black",
        linewidths=2,
        edge_color="gray",
    )
    plt.title(f"Граф конфликтов: {title}\n(Один цвет = Один слот)", pad=20, fontsize=12)

    print("\n[!] Окно с визуализацией графа открыто. Закройте его, чтобы продолжить.")
    plt.show()


def input_custom_task():
    print("\n--- Ввод своей задачи ---")
    try:
        n = int(input("Введите количество элементов (например, экзаменов): ").strip())
    except ValueError:
        print("Ошибка: нужно ввести число.")
        return

    subjects = []
    print("Введите названия элементов по одному:")
    for i in range(n):
        subj = input(f" {i + 1}: ").strip()
        subjects.append(subj if subj else f"Элемент {i + 1}")

    print("\nВставьте матрицу конфликтов (0 и 1). Дважды нажмите Enter для завершения:")
    print("Например: \n0 1 0\n1 0 1\n0 1 0")

    raw_text = []
    while True:
        line = input()
        if not line.strip():
            break
        raw_text.append(line)

    matrix = parse_matrix_text("\n".join(raw_text))

    if not matrix or len(matrix) != n or any(len(row) != n for row in matrix):
        print(
            "\nОшибка: Размер матрицы не совпадает с количеством элементов, или данные введены неверно."
        )
        return

    solve_and_visualize(subjects, matrix, title="Своя задача")


def main():
    while True:
        print("\n" + "=" * 45)
        print("    СОСТАВЛЕНИЕ РАСПИСАНИЙ (РАСКРАСКА ГРАФОВ)")
        print("=" * 45)
        print(" 1. Ввести свою задачу (Свои предметы и матрица)")
        print("-" * 45)
        print(" ПРИМЕРЫ (ПРЕСЕТЫ):")
        for idx, preset in enumerate(PRESETS, start=2):
            print(f" {idx}. {preset['name']}")
        print("-" * 45)
        print(" 0. Выход")

        choice = input("\nВыберите действие: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            input_custom_task()
        elif choice.isdigit():
            preset_idx = int(choice) - 2
            if 0 <= preset_idx < len(PRESETS):
                preset = PRESETS[preset_idx]
                solve_and_visualize(
                    preset["subjects"], preset["matrix"], title=preset["name"]
                )
            else:
                print("Неверный выбор.")
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()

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


def draw_and_show(matrix):
    adj_list = matrix_to_adj_list(matrix)
    colors_dict = color_planar_graph(adj_list)

    print("\n--- Результат ---")
    print("Словарь цветов (вершина: цвет):", colors_dict)

    G = nx.Graph(adj_list)
    palette = ["#FF6B6B", "#4ECDC4", "#FFE66D", "#1A535C", "#F7FFF7", "#FF9F1C"]
    colors_for_plot = [palette[colors_dict[node] % len(palette)] for node in G.nodes()]

    plt.figure(figsize=(6, 6))
    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=colors_for_plot,
        node_size=1200,
        font_weight="bold",
        font_color="black",
        edgecolors="black",
        linewidths=2,
    )
    plt.title("Раскраска планарного графа")
    plt.show()


def parse_matrix_text(text: str):
    matrix = []
    clean_text = text.replace(",", " ").replace("[", " ").replace("]", " ")

    for line in clean_text.split("\n"):
        line = line.strip()
        if not line:
            continue

        tokens = line.split()
        # Обработка сплошных строк цифр вида "010"
        if len(tokens) == 1 and len(tokens[0]) > 1:
            row = [int(c) for c in tokens[0]]
        else:
            row = [int(x) for x in tokens]

        if row:
            matrix.append(row)
    return matrix


PRESETS = [
    {"name": "Треугольник (полный граф)", "matrix": [[0, 1, 1], [1, 0, 1], [1, 1, 0]]},
    {
        "name": "Звезда",
        "matrix": [[0, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]],
    },
    {
        "name": "Граф с циклом",
        "matrix": [
            [0, 1, 0, 1, 1],
            [1, 0, 1, 0, 0],
            [0, 1, 0, 1, 0],
            [1, 0, 1, 0, 0],
            [1, 0, 0, 0, 0],
        ],
    },
    {
        "name": "Бинарное дерево",
        "matrix": [
            [0, 1, 1, 0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 1, 1, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 1, 1, 0, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 1, 1, 0],
            [0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        ],
    },
    {
        "name": "Колесо (Wheel)",
        "matrix": [
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 0, 1, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 0, 1, 0, 0, 0, 0, 0],
            [1, 0, 0, 1, 0, 1, 0, 0, 0, 0],
            [1, 0, 0, 0, 1, 0, 1, 0, 0, 0],
            [1, 0, 0, 0, 0, 1, 0, 1, 0, 0],
            [1, 0, 0, 0, 0, 0, 1, 0, 1, 0],
            [1, 0, 0, 0, 0, 0, 0, 1, 0, 1],
            [1, 1, 0, 0, 0, 0, 0, 0, 1, 0],
        ],
    },
]


def main():
    while True:
        print("\n" + "=" * 40)
        print("    РАСКРАСКА ПЛАНАРНЫХ ГРАФОВ")
        print("=" * 40)
        print(" 1. Ввести матрицу смежности вручную")
        print("-" * 40)
        for idx, preset in enumerate(PRESETS, start=2):
            print(f" {idx}. Пресет: {preset['name']}")
        print("-" * 40)
        print(" 0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "0":
            break

        elif choice == "1":
            print("\nВведите матрицу (дважды нажмите Enter для завершения):")
            raw_text = []
            while True:
                line = input()
                if not line.strip():
                    break
                raw_text.append(line)

            try:
                matrix = parse_matrix_text("\n".join(raw_text))
                if matrix:
                    draw_and_show(matrix)
            except Exception as e:
                print(f"Ошибка парсинга матрицы: {e}")

        elif choice.isdigit():
            preset_idx = int(choice) - 2
            if 0 <= preset_idx < len(PRESETS):
                draw_and_show(PRESETS[preset_idx]["matrix"])
            else:
                print("Неверный выбор.")
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()

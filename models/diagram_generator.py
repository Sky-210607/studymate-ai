from graphviz import Digraph
import os


def generate_diagram(keypoints):
    os.makedirs("outputs", exist_ok=True)

    dot = Digraph(format="png")
    dot.attr(rankdir="TB")

    points = [
        point.replace("•", "").strip()
        for point in keypoints.split("\n")
        if point.strip()
    ]

    for i, point in enumerate(points):
        dot.node(str(i), point)

        if i > 0:
            dot.edge(str(i - 1), str(i))

    output_path = "outputs/diagram"

    dot.render(output_path, cleanup=True)

    return "outputs/diagram.png"
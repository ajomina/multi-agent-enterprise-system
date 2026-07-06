import networkx as nx
import matplotlib.pyplot as plt


def draw_workflow():

    G = nx.DiGraph()

    G.add_edge(
        "Research Agent",
        "Analyst Agent"
    )

    G.add_edge(
        "Analyst Agent",
        "Reporting Agent"
    )

    G.add_edge(
        "Reporting Agent",
        "Review Agent"
    )

    pos = {

        "Research Agent": (0, 3),

        "Analyst Agent": (0, 2),

        "Reporting Agent": (0, 1),

        "Review Agent": (0, 0)

    }

    plt.figure(figsize=(8,6))

    nx.draw(

        G,

        pos,

        with_labels=True,

        arrows=True,

        node_size=5000,

        font_size=10,

        width=2

    )

    plt.title(

        "Multi-Agent Enterprise Workflow"

    )

    plt.axis("off")

    plt.show()
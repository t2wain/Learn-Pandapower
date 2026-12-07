import networkx as nx
from typing import Any
from pygraphviz import AGraph
import matplotlib.pyplot as plt


def get_subgraph(nw: nx.DiGraph, node_names: list[str]) -> nx.DiGraph:
    return nw.subgraph({node_names} | set(nw.neighbors(node_names)))


def _get_node_labels(nw: nx.DiGraph, attr_names: list[str]) -> dict[Any, str]:
    labels = {
        n: f"{n}\n{"\n".join([d.get(a, " ") for a in attr_names])}"
        for n, d in nw.nodes(data=True)
    }
    return labels


def _get_edge_labels(nw: nx.DiGraph, attr_names: list[str]) -> dict[Any, str]:
    labels = {
        e: f"{e}\n{"\n".join([d.get(a, " ") for a in attr_names])}"
        for e, d in nw.edges(data=True)
    }
    return labels


def configure_plot(nw: nx.DiGraph) -> dict:
    A : AGraph = nx.nx_agraph.to_agraph(nw)

    A.graph_attr.update(
        ranksep="1.0",   # default ~0.5
        nodesep="1.0"    # default ~0.25
    )

    for e in A.edges():
        e.attr["minlen"] = 5

    A.layout(prog="dot")

    pos = {
        n.get_name(): tuple(map(float, n.attr["pos"].split(",")))
        for n in A.nodes()
    }

    return pos


def plot_graph(nw: nx.DiGraph, pos: dict):
    # Draw the graph
    nx.draw(
        nw,
        pos,
        with_labels=False,
        node_color="lightblue",
        arrows=True
    )

    labels = nx.get_node_attributes(nw, "label")

    nx.draw_networkx_labels(
        nw,
        pos,
        labels=labels,
        font_size=10
    )

    # Extract edge labels from edge attributes
    edge_labels = nx.get_edge_attributes(nw, "label")

    # Draw edge labels
    nx.draw_networkx_edge_labels(
        nw,
        pos,
        edge_labels=edge_labels,
        font_size=8,
    )

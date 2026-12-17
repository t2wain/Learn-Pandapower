import networkx as nx
from networkx.algorithms.approximation import steiner_tree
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


def configure_plot(nw: nx.DiGraph) -> dict[str, tuple[float, ...]]:
    A : AGraph = nx.nx_agraph.to_agraph(nw)

    A.graph_attr.update(
        ranksep="1.0",   # default ~0.5
        nodesep="1.0"    # default ~0.25
    )

    A.edge_attr["minlen"] = 5
    
    # for e in A.edges():
    #     e.attr["minlen"] = 5

    return get_position_attr(A, True)


def get_position_attr(agraph: AGraph, do_layout: bool = False) -> dict[str, tuple[float, ...]]:
    pos = {}
    if do_layout:
        agraph.layout(prog="dot")
    if agraph.has_layout:
        pos = {
            n.get_name(): tuple(map(float, n.attr["pos"].split(",")))
            for n in agraph.nodes()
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


def get_sub_network(nw: nx.DiGraph, nodes: list[str]) -> nx.DiGraph:
    # 1. Original DiGraph with islands
    target_set = set(nodes)

    # 2. Convert to undirected for Steiner tree calculation
    UG = nw.to_undirected(as_view=True)
    undirected_sub = nx.Graph()

    for component in nx.connected_components(UG):
        island_targets = list(target_set.intersection(component))
        if len(island_targets) > 1:
            island_UG = UG.subgraph(component)
            island_tree = steiner_tree(island_UG, island_targets)
            undirected_sub = nx.compose(undirected_sub, island_tree)
        elif len(island_targets) == 1:
            undirected_sub.add_node(island_targets[0])

    # 3. Map back to the original DiGraph (preserving exact edge directions & data)
    final_DG = nx.DiGraph()

    # Add all selected nodes with their original attributes
    for n in undirected_sub.nodes():
        final_DG.add_node(n, **nw.nodes[n])

    # Check both (u, v) and (v, u) in the original DiGraph for each tree edge
    for u, v in undirected_sub.edges():
        if nw.has_edge(u, v):
            final_DG.add_edge(u, v, **nw.edges[u, v])
        if nw.has_edge(v, u):
            final_DG.add_edge(v, u, **nw.edges[v, u])

    # 4. Add all immediate neighbors (both incoming and outgoing) of target_nodes
    for target in nodes:
        if target in nw:
            # Incoming edges: predecessor -> target
            for pred in nw.predecessors(target):
                final_DG.add_node(pred, **nw.nodes[pred])
                final_DG.add_edge(pred, target, **nw.edges[pred, target])
                
            # Outgoing edges: target -> successor
            for succ in nw.successors(target):
                final_DG.add_node(succ, **nw.nodes[succ])
                final_DG.add_edge(target, succ, **nw.edges[target, succ])


    return final_DG
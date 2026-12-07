# Python libraries

1. NetworkX
1. PyGraphviz (Graphviz)
1. pypdot
1. Dash Cytoscape
1. PyVis
1. rustworkx + Graphviz export
1. NetworkX + PyGraphviz + Dash Cytoscape
1. **graphviz** (Official)
1. Diagram
1. Plotly Network Graphs
1. Bokeh
1. igraph

**ACII / Unicode terminal diagrams**

1. treelib
1. rich

## Examples

### PyGraphViz

```python
from networkx.drawing.nx_agraph import to_agraph

A = to_agraph(G)

A.graph_attr["rankdir"] = "LR"
A.graph_attr["splines"] = "ortho"

A.draw("sld.svg", prog="dot")
```

Advantages:

- NetworkX has native support:
- Supports Graphviz clusters
- Supports subgraphs
- Supports orthogonal routing
- Supports rank constraints
- Supports all DOT features
- Produces publication-quality PDFs/PNGs/SVGs

### pydot

```python
from networkx.drawing.nx_pydot import to_pydot

P = to_pydot(G)

P.write_svg("sld.svg")
```

### graphviz

```python
from graphviz import Digraph

dot = Digraph()
dot.node("BUS1")
dot.node("MCC1")
dot.edge("BUS1", "MCC1")
```

Pros:

- Very clean API
- Excellent SVG output
- Maintained

Cons:

- Doesn't integrate naturally with NetworkX
- You must manually walk nodes and edges

### Rich

```python
from rich.tree import Tree
from rich import print

tree = Tree("[bold blue]UTILITY 138kV[/]")

cb = tree.add("CB-101")
t1 = cb.add("T1 138/13.8kV")
bus = t1.add("BUS-A")

fdr1 = bus.add("FDR-01")
mcc = fdr1.add("MCC-1")
mcc.add("MOTOR-A (250HP)")
mcc.add("MOTOR-B (150HP)")

fdr2 = bus.add("FDR-02")
fdr2.add("LOAD-1")

print(tree)
```
```text
UTILITY 138kV
└── CB-101
    └── T1 138/13.8kV
        └── BUS-A
            ├── FDR-01
            │   └── MCC-1
            │       ├── MOTOR-A (250HP)
            │       └── MOTOR-B (150HP)
            └── FDR-02
                └── LOAD-1
```

Pros:

- Best-looking CLI output
- Supports colors
- Supports tables
- Works well with NetworkX reporting tools

Cons:

- Still tree-oriented
- Not a true layout engine

### treelib

```python
from treelib import Tree

tree = Tree()

tree.create_node("UTILITY 138kV", "utility")
tree.create_node("CB-101", "cb", parent="utility")
tree.create_node("T1 138/13.8kV", "t1", parent="cb")
tree.create_node("BUS-A", "bus", parent="t1")

tree.create_node("FDR-01", "fdr1", parent="bus")
tree.create_node("MCC-1", "mcc1", parent="fdr1")
tree.create_node("MOTOR-A", "motora", parent="mcc1")
tree.create_node("MOTOR-B", "motorb", parent="mcc1")

tree.create_node("FDR-02", "fdr2", parent="bus")
tree.create_node("LOAD-1", "load1", parent="fdr2")

tree.show()
```
```text
UTILITY 138kV
└── CB-101
    └── T1 138/13.8kV
        └── BUS-A
            ├── FDR-01
            │   └── MCC-1
            │       ├── MOTOR-A
            │       └── MOTOR-B
            └── FDR-02
                └── LOAD-1
```

Pros:

- Excellent node management
- Search nodes
- Parent/child traversal
- Good for protection-zone or feeder hierarchy models

Cons:

- Assumes a tree
- Not ideal for mesh networks or tie breakers
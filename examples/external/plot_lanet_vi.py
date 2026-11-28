"""
=========
LaNet-vi
=========

`LaNet-vi <https://github.com/CoNexDat/LaNet-vi>`_ draws the hierarchical
structure of a graph through its k-core decomposition: every node sits in a
concentric ring by its shell index (core number), so the nested hierarchy from
the periphery to the densest core is visible at a glance, even for graphs with
tens of thousands of nodes. The ``lanet_vi`` package takes NetworkX graphs
directly and renders them with matplotlib, so there is no export step.

Below we color the same graph by ``nx.core_number`` on a spring layout and draw
the k-core view of that graph.
"""

import matplotlib.pyplot as plt
import networkx as nx
import lanet_vi

G = nx.les_miserables_graph()
core = nx.core_number(G)


# %%
# Conventional layout, colored by core number
# -------------------------------------------
#
# The spring layout places nodes by edge attraction; the color encodes the same
# core number that LaNet-vi uses for its rings.

pos = nx.spring_layout(G, seed=0)
fig, ax = plt.subplots(figsize=(8, 8))
nx.draw(
    G,
    pos,
    ax=ax,
    node_size=40,
    node_color=[core[node] for node in G],
    cmap="viridis",
    width=0.4,
)
ax.set_title("spring layout, colored by nx.core_number")
plt.show()


# %%
# K-core view with LaNet-vi
# -------------------------
#
# ``lanet_vi.draw`` returns a matplotlib figure. Nodes with the largest core
# number sit in the central ring, matching the colors above.

fig = lanet_vi.draw(G)
plt.show()


# %%
# Use only the positions
# ----------------------
#
# ``lanet_vi.lanetvi_layout`` returns a position dict, like ``nx.spring_layout``,
# so the LaNet-vi picture can also be drawn with NetworkX's own drawing code.

pos = lanet_vi.lanetvi_layout(G)
nx.draw(
    G,
    pos,
    node_size=20,
    node_color=[core[node] for node in G],
    cmap="viridis",
    width=0.3,
)
plt.show()

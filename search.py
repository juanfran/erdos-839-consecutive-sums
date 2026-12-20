"""Reproduce the two residue searches. Uses NetworkX 3.3, Python 3.10.
The proof and both certificate checkers do not require NetworkX.
"""
import networkx as nx
from block import C, U, V, pair_holes, require

H = set(pair_holes(32, C))


def search_u():
    """Branch on increasing subsets of 3 mod 6 in a period of 192."""
    best = []

    def visit(a):
        nonlocal best
        if len(a) > len(best) and all(
            sum((a * 6)[i:i+5]) % 64 in H for i in range(len(a))
        ):
            best = a
        for x in range(3, 192, 6):
            if a and x <= a[-1]:
                continue
            if len(a) + 1 + (189-x)//6 <= len(best):
                return
            if len(a) >= 4 and (sum(a[-4:]) + x) % 64 not in H:
                continue
            visit(a + [x])

    visit([])
    return tuple(best)


def search_v():
    """Look for a short cycle covering required marks and respecting H."""
    period = 576
    graph = nx.DiGraph()
    for b in range(period):
        for h in range(1, 37):
            # Distance from 2b-h to the strictly next required pair sum.
            dist = (18 - (2*b-h) - 1) % 36 + 1
            for g in range(1, dist-h+1):
                if (3*b-h+g) % 64 in H:
                    graph.add_edge((b, h), ((b+g) % period, g))
    best = None
    for comp in nx.strongly_connected_components(graph):
        if len(comp) < 2:
            continue
        for v in comp:
            if v[0] >= v[1]:  # begin just after a wrap
                continue
            paths = nx.single_source_shortest_path(graph, v)
            for u in graph.predecessors(v):
                if u in paths and (best is None or len(paths[u]) < len(best)):
                    best = paths[u]
    require(best and sum(h for _, h in best) == period, "period")
    return tuple(sorted(b for b, _ in best))


if __name__ == "__main__":
    u, v = search_u(), search_v()
    print("U =", u)
    print("V =", v)
    require((u,v) == (U,V), "different cycle or subset, check version and ties")
    print("PASS: reproduced both residue lists")


from typing import Dict

import networkx as nx


def score_graph_anomalies(graph: nx.DiGraph) -> Dict[str, float]:
    """Heuristic real-time anomaly score per node (replace with trained GNN outputs)."""
    scores: Dict[str, float] = {}
    for node in graph.nodes:
        out_weight = sum(graph[node][nbr].get("bytes_sent", 0) for nbr in graph.successors(node))
        out_degree = graph.out_degree(node)
        scores[node] = float(out_weight) * (1.0 + out_degree)
    return scores

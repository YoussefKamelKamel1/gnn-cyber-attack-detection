from typing import Iterable

import networkx as nx

from cybergnn.data import NetworkEvent


def build_connection_graph(events: Iterable[NetworkEvent]) -> nx.DiGraph:
    """Build a directed graph from streaming network events."""
    graph = nx.DiGraph()
    for ev in events:
        src = f"ip:{ev.src_ip}"
        dst = f"ip:{ev.dst_ip}"
        graph.add_node(src, device=ev.src_device)
        graph.add_node(dst, device=ev.dst_device)

        if graph.has_edge(src, dst):
            graph[src][dst]["count"] += 1
            graph[src][dst]["bytes_sent"] += ev.bytes_sent
        else:
            graph.add_edge(src, dst, count=1, bytes_sent=ev.bytes_sent, last_seen=ev.timestamp)
    return graph

from cybergnn.data import NetworkEvent
from cybergnn.graph import build_connection_graph


def test_graph_builder_creates_nodes_and_edges() -> None:
    events = [
        NetworkEvent("10.0.0.1", "10.0.0.2", "a", "b", 1000, 10, 1.0),
        NetworkEvent("10.0.0.1", "10.0.0.2", "a", "b", 500, 12, 2.0),
    ]
    g = build_connection_graph(events)
    assert g.number_of_nodes() == 2
    assert g.number_of_edges() == 1
    edge = g["ip:10.0.0.1"]["ip:10.0.0.2"]
    assert edge["count"] == 2

import argparse
import random

from cybergnn.data import NetworkEvent
from cybergnn.graph import build_connection_graph
from cybergnn.inference import top_k_alerts
from cybergnn.streaming import score_graph_anomalies
from cybergnn.utils import load_yaml


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run realtime graph anomaly detection demo")
    parser.add_argument("--config", required=True)
    return parser.parse_args()


def synthesize_events(n: int, seed: int = 42):
    random.seed(seed)
    devices = ["host-a", "host-b", "host-c", "db-1", "srv-9"]
    ips = ["10.0.0.1", "10.0.0.2", "10.0.0.3", "10.0.1.8", "10.0.2.5"]

    events = []
    for i in range(n):
        src_idx = random.randrange(len(ips))
        dst_idx = random.randrange(len(ips))
        if i % 25 == 0:
            # Inject occasional suspicious high-volume flows.
            bytes_sent = random.randint(100000, 500000)
        else:
            bytes_sent = random.randint(100, 20000)

        events.append(
            NetworkEvent(
                src_ip=ips[src_idx],
                dst_ip=ips[dst_idx],
                src_device=devices[src_idx],
                dst_device=devices[dst_idx],
                bytes_sent=bytes_sent,
                duration_ms=random.randint(10, 800),
                timestamp=float(i),
            )
        )
    return events


def main() -> None:
    args = parse_args()
    cfg = load_yaml(__import__("pathlib").Path(args.config))

    events = synthesize_events(n=cfg.get("sample_events", 200), seed=cfg.get("seed", 42))
    graph = build_connection_graph(events)
    scores = score_graph_anomalies(graph)
    alerts = top_k_alerts(scores, k=cfg.get("top_k_alerts", 5))

    print({"nodes": graph.number_of_nodes(), "edges": graph.number_of_edges()})
    print("Top alerts:")
    for node, score in alerts:
        print(f"  {node}: {score:.2f}")


if __name__ == "__main__":
    main()

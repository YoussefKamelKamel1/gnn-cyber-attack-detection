# Architecture

## Components
1. Stream Ingest: converts flow records into typed events.
2. Graph Builder: creates temporal connection graphs from events.
3. GNN Scorer: predicts anomaly/risk scores per node or edge.
4. Alert Engine: applies thresholds and prioritizes actionable alerts.
5. Monitoring: tracks drift, latency, and model degradation.

## Design Goal
Support low-latency detection while retaining graph-context signal needed for lateral movement and botnet detection.

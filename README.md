# Graph Neural Networks for Cyber-Attack Detection

Real-time graph anomaly detection system for cyber defense.

## Field
Cybersecurity + Machine Learning

## Problem Setup
Network traffic is modeled as a dynamic graph.
- Nodes: devices, IPs
- Edges: observed connections and flow interactions

Target attacks:
- lateral movement
- botnet coordination

## Five Core Contributions
1. Streaming graph construction pipeline from raw network flows to temporal graph snapshots.
2. Real-time GNN-based anomaly detector with node and edge risk scoring.
3. Attack-pattern-aware training objective for lateral movement and botnet behaviors.
4. Explainability module that returns suspicious subgraph evidence for SOC analysts.
5. Deployment-ready low-latency inference loop with drift monitoring and alert thresholds.

## Project Structure
- src/cybergnn/data: parsing and feature engineering
- src/cybergnn/graph: graph builders and temporal windows
- src/cybergnn/models: GNN architectures
- src/cybergnn/streaming: real-time ingest and scoring
- src/cybergnn/training: training routines and losses
- src/cybergnn/inference: serving-time detection
- src/cybergnn/evaluation: metrics and benchmarking
- configs: data/model/pipeline configuration
- docs: research design and publishing plan

## Target Venues
- USENIX Security
- NDSS
- IEEE S&P

## Quick Start
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
python scripts/run_realtime_demo.py --config configs/pipeline/realtime.yaml
```

## Research Focus
A clean integration of graph-based modeling and low-latency anomaly detection for practical cyber operations.

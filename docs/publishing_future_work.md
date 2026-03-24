# Future Work for Publishing

This document captures the concrete work needed to turn this project into a publishable paper for top security venues.

## 1) Dataset and Threat Realism
- Integrate benchmark datasets (CICIDS, UNSW-NB15, DARPA-like enterprise traces).
- Add realistic lateral movement and botnet campaign scenarios.
- Build train/val/test splits by time to avoid leakage.

## 2) Strong Model Baselines
- Compare with non-graph baselines (XGBoost, isolation forest, LSTM on flows).
- Compare with graph baselines (GCN, GraphSAGE, GAT, temporal GNN variants).
- Report both detection quality and inference latency.

## 3) Evaluation Required by Reviewers
- Metrics: AUC-ROC, AUC-PR, F1, false positive rate at SOC-operational thresholds.
- Time-to-detect and alert quality for multi-stage attacks.
- Robustness under encrypted traffic and partial observability.

## 4) Ablations and Analysis
- Remove temporal edges, remove device features, remove IP-role context.
- Analyze contribution of each feature group and architecture block.
- Add error analysis on false positives/false negatives by attack stage.

## 5) Systems and Deployment Evidence
- End-to-end throughput and p95 latency at streaming scale.
- Drift monitoring and model update strategy in production-like loops.
- Explainability quality: can analysts verify flagged subgraphs quickly?

## 6) Write-up Plan
- Positioning: real-time graph anomaly detection for practical SOC workflows.
- Emphasize novel integration of streaming graph construction + GNN scoring + operational evidence.
- Align experiments with venue expectations (USENIX, NDSS, IEEE S&P).

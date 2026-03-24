import torch
from torch import nn


class AnomalyGNN(nn.Module):
    """Minimal GNN-style model placeholder for node risk scoring."""

    def __init__(self, in_dim: int = 16, hidden_dim: int = 64, out_dim: int = 1):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, out_dim),
            nn.Sigmoid(),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)

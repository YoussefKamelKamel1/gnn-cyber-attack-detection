import torch
import torch.nn.functional as F


def training_step(model, features: torch.Tensor, labels: torch.Tensor) -> torch.Tensor:
    preds = model(features).squeeze(-1)
    return F.binary_cross_entropy(preds, labels.float())

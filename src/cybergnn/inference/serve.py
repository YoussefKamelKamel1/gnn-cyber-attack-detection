from typing import Dict, List, Tuple


def top_k_alerts(scores: Dict[str, float], k: int = 5) -> List[Tuple[str, float]]:
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:k]

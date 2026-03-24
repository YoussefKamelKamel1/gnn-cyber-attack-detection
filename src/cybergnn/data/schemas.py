from dataclasses import dataclass


@dataclass
class NetworkEvent:
    src_ip: str
    dst_ip: str
    src_device: str
    dst_device: str
    bytes_sent: int
    duration_ms: int
    timestamp: float

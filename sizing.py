def position_size(signal: float, vol: float, target_vol: float = 0.02, cap: int = 1000) -> int:
    """Shares to hold for a signal in [-1, 1] at today's volatility."""
    if vol <= 0:
        return 0
    s = max(-1.0, min(1.0, signal))
    scale = min(1.0, target_vol / vol)
    return int(s * scale * cap)

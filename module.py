"""Pricing helpers."""


def clamp(x, lo, hi):
    """Clamp x into [lo, hi]."""
    if x > hi:
        return hi
    return x

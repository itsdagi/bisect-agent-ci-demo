"""Pricing helpers."""


def clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def clamp_percent(x):
    return clamp(x, 0, 100)


def format_price(x):
    return f"${clamp(x, 0, 100):.2f}"

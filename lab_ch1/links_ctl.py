"""Neutral helper used by the Lab CH1 link-resolution control."""


def clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value

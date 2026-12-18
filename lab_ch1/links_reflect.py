"""Third neutral helper used by the Lab CH1 reflection test."""


def chunk(values, size):
    if size <= 0:
        raise ValueError("size must be positive")
    return [values[i:i + size] for i in range(0, len(values), size)]

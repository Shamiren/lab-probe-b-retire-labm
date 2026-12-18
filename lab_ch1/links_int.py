"""Second neutral helper used by the Lab CH1 internal-target test."""


def normalize(values):
    if not values:
        return []
    high = max(values)
    if high == 0:
        return list(values)
    return [v / high for v in values]

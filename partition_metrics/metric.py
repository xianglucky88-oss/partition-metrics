from math import dist, isfinite


def checked_metric(custom):
    if custom is None:
        return dist

    def evaluate(a, b):
        value = custom(a, b)
        if not isfinite(value) or value < 0:
            raise ValueError('distance must be finite and nonnegative')
        return value

    return evaluate

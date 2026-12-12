def aligned(reference, candidate):
    if reference.keys() != candidate.keys():
        raise ValueError('partitions must contain the same sample IDs')
    if not reference:
        raise ValueError('no samples to compare')
    return tuple(reference.values()), tuple(candidate[key] for key in reference)

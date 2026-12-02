import random

identity = lambda x: x


def shuffled(iterable):
    items = list(iterable)
    random.shuffle(items)
    return items


def argmin_random_tie(seq, key=identity):
    return min(shuffled(seq), key=key)


def count(seq):
    return sum(map(bool, seq))


def first(iterable, default=None):
    return next(iter(iterable), default)

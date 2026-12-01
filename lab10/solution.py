import numpy as np


def make_table(rows, columns):
    return np.arange(rows * columns, dtype=int).reshape((rows, columns)).tolist()


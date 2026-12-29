# Author : Tishad07

import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    n = max(len(x),len(y))

    sum:float = 0.0
    for i in range(n) :

        sum += x[i] * y[i]

    return sum

# Author : Tishad07

import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """

    x = np.asarray(x,dtype=float)
    exp = np.exp(x)
    nExp = np.exp(-x)

    negExp = exp - nExp
    posExp = exp + nExp

    ans = negExp / posExp

    return ans

    

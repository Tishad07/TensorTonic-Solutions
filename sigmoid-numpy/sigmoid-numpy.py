# Author : Tishad07

import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """

    x = np.asarray(x, dtype=float)

    ans = 1 / (1 + np.exp(-x))

    if ans.ndim == 0:
        return float(ans)

    return ans

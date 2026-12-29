# Author : Tishad07

import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """

    a = np.asarray(x,dtype=float)
    erf = np.vectorize(math.erf,otypes=[float])
    
    ans = (a/2) * (1+erf(a/np.sqrt(2)))

    return ans
        
    
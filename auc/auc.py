import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """

    x = fpr
    y = tpr
    ans = 0.0
    
    for i in range(len(fpr)-1):
        ans += (x[i+1] - x[i]) * ((y[i] + y[i+1]) / 2)

    return ans
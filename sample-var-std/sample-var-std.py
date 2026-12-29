# Author : Tishad07

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """

    n = len(x)
    total:float = 0.0
    
    for i in range(n):
        total += x[i]

    mean:float = total / n
    itr:float = 0.0
    
    for i in range(n):
        itr += (x[i] - mean) ** 2

    variance = (1/(n-1))*itr

    sd = np.sqrt(variance)

    return {
        "variance": float(variance), 
        "standard_deviation": float(sd)
    }
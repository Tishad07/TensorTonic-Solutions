# Author : Tishad07

def gradientFunc(a:float,b:float,c:float,x:float) -> float:
    dydx = 2*a*x + b
    return dydx

def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """

    x:float = x0

    for i in range(steps):
        dydx:float = gradientFunc(a,b,c,x)
        x = x - (lr*dydx)

    return x


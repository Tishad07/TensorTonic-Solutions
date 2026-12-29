# Author : Tishad07

import math

def euclideanFunc(a:list) -> float:
    total = 0.0

    for i in range(len(a)):
        total += a[i]**2

    return math.sqrt(total)
    

def cosine_similarity(a:list, b:list) -> float:

    dot = 0.0

    for i in range(len(a)):
        dot += a[i]*b[i]

    totalA = euclideanFunc(a)
    totalB = euclideanFunc(b)

    if totalA == 0.0 or totalB == 0.0:
        return 0.0

    ans = dot / (totalA * totalB)

    return float(ans)

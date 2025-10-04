import math

def norma_vector(v):
    """
    Devuelve la norma (módulo) de un vector v.
    """
    return math.sqrt(sum(x**2 for x in v))

# Ejemplo de uso:
vec = [3, 4]
print("Norma del vector:", norma_vector(vec))
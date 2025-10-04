def son_paralelos(v1, v2):
    """
    Devuelve True si los vectores v1 y v2 son paralelos, False en caso contrario.
    Dos vectores son paralelos si existe un escalar k tal que v1 = k * v2.
    """
    if len(v1) != len(v2):
        return False

    k = None
    for a, b in zip(v1, v2):
        if b == 0:
            if a != 0:
                return False
            else:
                continue
        ratio = a / b
        if k is None:
            k = ratio
        elif ratio != k:
            return False
    return True

# Ejemplo de uso:
vec1 = [2, 4, 6]
vec2 = [1, 2, 3]
if son_paralelos(vec1, vec2):
    print("Los vectores son paralelos.")
else:
    print("Los vectores NO son paralelos.")
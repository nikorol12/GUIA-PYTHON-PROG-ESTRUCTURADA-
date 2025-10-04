def son_ortogonales(v1, v2):
    """
    Devuelve True si los vectores v1 y v2 son ortogonales (producto escalar = 0), False en caso contrario.
    """
    producto = sum(a * b for a, b in zip(v1, v2))
    return producto == 0

# Ejemplo de uso:
vec1 = [1, 2, -2]
vec2 = [2, -1, 1]
if son_ortogonales(vec1, vec2):
    print("Los vectores son ortogonales.")
else:
    print("Los vectores NO son ortogonales.")
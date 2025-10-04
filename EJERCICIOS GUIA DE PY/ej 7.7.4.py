def producto_escalar(v1, v2):
    """
    Devuelve el producto escalar de dos vectores (listas) de igual longitud.
    """
    return sum(a * b for a, b in zip(v1, v2))

# Ejemplo de uso:
vec1 = [1, 2, 3]
vec2 = [4, 5, 6]
print("Producto escalar:", producto_escalar(vec1, vec2))
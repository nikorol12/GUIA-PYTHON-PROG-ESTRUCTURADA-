def triangular_superior(matriz):
    """
    Devuelve una matriz triangular superior usando eliminación gaussiana.
    La matriz original no se modifica.
    """
    import copy
    n = len(matriz)
    m = copy.deepcopy(matriz)
    for i in range(n):
        # Evitar división por cero
        if m[i][i] == 0:
            for k in range(i+1, n):
                if m[k][i] != 0:
                    m[i], m[k] = m[k], m[i]
                    break
        for j in range(i+1, n):
            if m[i][i] == 0:
                continue
            factor = m[j][i] / m[i][i]
            for k in range(i, n):
                m[j][k] -= factor * m[i][k]
    return m

# Ejemplo de uso:
matriz = [
    [2, 1, -1],
    [-3, -1, 2],
    [-2, 1, 2]
]
triangular = triangular_superior(matriz)
for fila in triangular:
    print(fila)
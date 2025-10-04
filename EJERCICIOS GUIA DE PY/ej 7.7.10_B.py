def producto_matrices(m1, m2):
    """
    Recibe dos matrices (listas de listas) y devuelve su producto matricial.
    """
    filas_m1 = len(m1)
    columnas_m1 = len(m1[0])
    columnas_m2 = len(m2[0])
    # Inicializar la matriz resultado con ceros
    resultado = [[0 for _ in range(columnas_m2)] for _ in range(filas_m1)]
    for i in range(filas_m1):
        for j in range(columnas_m2):
            for k in range(columnas_m1):
                resultado[i][j] += m1[i][k] * m2[k][j]
    return resultado

# Ejemplo de uso:
matriz1 = [
    [1, 2],
    [3, 4]
]
matriz2 = [
    [5, 6],
    [7, 8]
]
resultado = producto_matrices(matriz1, matriz2)
print(resultado)
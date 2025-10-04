def sumar_matrices(m1, m2):
    """
    Recibe dos matrices (listas de listas) y devuelve una nueva matriz con la suma elemento a elemento.
    """
    filas = len(m1)
    columnas = len(m1[0])
    return [[m1[i][j] + m2[i][j] for j in range(columnas)] for i in range(filas)]

# Ejemplo de uso:
matriz1 = [
    [1, 2, 3],
    [4, 5, 6]
]
matriz2 = [
    [7, 8, 9],
    [10, 11, 12]
]
resultado = sumar_matrices(matriz1, matriz2)
print(resultado)
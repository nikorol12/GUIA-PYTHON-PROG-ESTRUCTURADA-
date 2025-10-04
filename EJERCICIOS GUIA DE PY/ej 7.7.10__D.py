import numpy as np

def son_linealmente_independientes(lista_vectores):
    """
    Recibe una lista de vectores (listas o tuplas) y devuelve True si son linealmente independientes, False si no.
    """
    matriz = np.array(lista_vectores).T  # Cada vector como columna
    rango = np.linalg.matrix_rank(matriz)
    return rango == len(lista_vectores)

# Ejemplo de uso:
vectores = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
]
print(son_linealmente_independientes(vectores))  # True

vectores2 = [
    [1, 2, 3],
    [2, 4, 6],
    [3, 6, 9]
]
print(son_linealmente_independientes(vectores2))  # False
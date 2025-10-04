def invertir_lista_inplace(lista):
    """
    Invierte la lista dada en el lugar, sin usar listas auxiliares.
    """
    izquierda = 0
    derecha = len(lista) - 1
    while izquierda < derecha:
        lista[izquierda], lista[derecha] = lista[derecha], lista[izquierda]
        izquierda += 1
        derecha -= 1

# Ejemplo de uso:
palabras = ["di", "buen", "dia", "a", "papa"]
invertir_lista_inplace(palabras)
print(palabras)
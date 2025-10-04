def invertir_lista(lista):
    """
    Devuelve una nueva lista con los elementos de 'lista' en orden invertido.
    """
    return lista[::-1]

# Ejemplo de uso:
palabras = ["di", "buen", "dia", "a", "papa"]
invertida = invertir_lista(palabras)
print(invertida)
def empaquetar(lista):
    """
    Devuelve una lista de tuplas (valor, cantidad de repeticiones consecutivas).
    """
    if not lista:
        return []
    resultado = []
    actual = lista[0]
    contador = 1
    for elem in lista[1:]:
        if elem == actual:
            contador += 1
        else:
            resultado.append((actual, contador))
            actual = elem
            contador = 1
    resultado.append((actual, contador))
    return resultado

# Ejemplo de uso:
print(empaquetar([1,1,1,3,5,1,1,3,3]))  # [(1,3),(3,1),(5,1),(1,2),(3,2)]
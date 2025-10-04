def clasificar_por_k(lista, k):
    """
    Devuelve cuatro listas:
    - menores: elementos menores que k
    - mayores: elementos mayores que k
    - iguales: elementos iguales a k
    - multiplos: elementos múltiplos de k
    """
    menores = [x for x in lista if x < k]
    mayores = [x for x in lista if x > k]
    iguales = [x for x in lista if x == k]
    multiplos = [x for x in lista if x % k == 0]
    return menores, mayores, iguales, multiplos

# Ejemplo de uso:
numeros = [2, 3, 4, 5, 6, 7, 8, 9, 10]
k = 5
menores, mayores, iguales, multiplos = clasificar_por_k(numeros, k)
print("Menores que k:", menores)
print("Mayores que k:", mayores)
print("Iguales a k:", iguales)
print("Múltiplos de k:", multiplos)
import math

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def analizar_lista(lista):
    # Lista de primos
    primos = [x for x in lista if es_primo(x)]
    # Sumatoria y promedio
    suma = sum(lista)
    promedio = suma / len(lista) if lista else 0
    # Lista de factoriales
    factoriales = [math.factorial(x) for x in lista]
    return primos, suma, promedio, factoriales

# Ejemplo de uso:
numeros = [2, 3, 4, 5, 6, 7]
primos, suma, promedio, factoriales = analizar_lista(numeros)
print("Primos:", primos)
print("Sumatoria:", suma)
print("Promedio:", promedio)
print("Factoriales:", factoriales)
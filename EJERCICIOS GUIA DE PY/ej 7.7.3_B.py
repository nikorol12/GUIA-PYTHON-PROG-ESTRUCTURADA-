def pedir_voto(nombres, p, n):
    """
    Imprime el mensaje "Estimado <nombre> vote por mí" para los n nombres
    que se encuentran a partir de la posición p en la tupla nombres.
    """
    for i in range(p, p + n):
        if i < len(nombres):
            print("Estimado", nombres[i], "vote por mí")

# Ejemplo de uso:
nombres = ("Ana", "Luis", "María", "Pedro", "Sofía")
pedir_voto(nombres, 1, 3)
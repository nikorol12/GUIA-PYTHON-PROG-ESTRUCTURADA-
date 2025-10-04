def pedir_voto(nombres_generos, p, n):
    """
    Imprime el mensaje "Estimado/a <nombre> vote por mí" para los n nombres
    que se encuentran a partir de la posición p en la tupla nombres_generos.
    Cada elemento es una tupla (nombre, genero), donde genero es 'M' o 'F'.
    """
    for i in range(p, p + n):
        if i < len(nombres_generos):
            nombre, genero = nombres_generos[i]
            saludo = "Estimado" if genero == "M" else "Estimada"
            print(f"{saludo} {nombre} vote por mí")

# Ejemplo de uso:
nombres_generos = (
    ("Ana", "F"),
    ("Luis", "M"),
    ("María", "F"),
    ("Pedro", "M"),
    ("Sofía", "F")
)
pedir_voto(nombres_generos, 1, 3)
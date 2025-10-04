def formatear_nombres(lista_tuplas):
    """
    Recibe una lista de tuplas (apellido, nombre, inicial_segundo_nombre)
    y devuelve una lista de cadenas con el formato: 'nombre inicial. apellido'
    """
    return [f"{nombre} {inicial}. {apellido}" for apellido, nombre, inicial in lista_tuplas]

# Ejemplo de uso:
personas = [
    ("García", "Juan", "A"),
    ("Pérez", "María", "B"),
    ("López", "Carlos", "C")
]
resultado = formatear_nombres(personas)
print(resultado)
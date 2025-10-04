def fichas_encajan(cadena):
  
    ficha1_str, ficha2_str = cadena.split()

    ficha1 = tuple(map(int, ficha1_str.split('-')))
    ficha2 = tuple(map(int, ficha2_str.split('-')))

    return ficha1[0] in ficha2 or ficha1[1] in ficha2

print(fichas_encajan("3-4 2-5"))  
print(fichas_encajan("3-4 4-5"))  
print(fichas_encajan("6-6 6-1"))  
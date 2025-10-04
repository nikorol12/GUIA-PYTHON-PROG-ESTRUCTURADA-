def esta_ordenada(tupla):
    for i in range(len(tupla)-1):
        if tupla[i] > tupla[i+1]:
            return False
    return True

print(esta_ordenada((1, 2, 3, 4)))   # True
print(esta_ordenada((1, 3, 2, 4)))   # False

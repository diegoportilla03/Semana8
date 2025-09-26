def llenar_lista(n):
    lista = []
    for i in range(n):
        numero = int(input(f"Ingrese el número {i+1}: "))
        lista.append(numero)
    return lista

# Ejemplo de uso
numeros = llenar_lista(5)
print("Lista final:", numeros)
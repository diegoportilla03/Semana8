# Crear la función promedio usando la función sumatoria

def sumatoria(lista):
    total = 0
    for x in lista:
        total += x
    return total

def promedio(lista):
    if not lista:  # Evita división entre cero
        raise ValueError("La lista está vacía; no se puede calcular el promedio.")
    return sumatoria(lista) / len(lista)

# Ejemplo de uso
numeros = [5, 10, 15]
print("Lista:", numeros)
print("Promedio:", promedio(numeros))
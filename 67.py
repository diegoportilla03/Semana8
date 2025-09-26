def sumatoria(lista):
    total = 0
    for x in lista:
        total += x
    return total

def promedio(lista):
    if not lista:
        raise ValueError("La lista está vacía; no se puede calcular el promedio.")
    return sumatoria(lista) / len(lista)

def ordena_creciente(lista):
    return sorted(lista)

def ordena_decreciente(lista):
    return sorted(lista, reverse=True)

def elimina_por_indice(lista, i):
    if i < 0 or i >= len(lista):
        raise IndexError(f"Índice {i} fuera de rango para lista de tamaño {len(lista)}")
    nuevo = lista[:]
    nuevo.pop(i)
    return nuevo

def elimina_por_dato(lista, dato):
    nuevo = lista[:]
    if dato not in nuevo:
        raise ValueError(f"El dato {dato} no está en la lista.")
    nuevo.remove(dato)
    return nuevo

def estadisticas(lista):
    if not lista:
        raise ValueError("La lista está vacía; no se pueden calcular estadísticas.")
    avg = sumatoria(lista) / len(lista)
    return avg, max(lista), min(lista)
nums = [10, 5, 7, 3, 12]
print(ordena_creciente(nums))         
print(elimina_por_indice(nums, 2))    
print(elimina_por_dato(nums, 7))      
print(estadisticas(nums))      
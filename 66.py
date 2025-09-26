def reprobados(nombres, calificaciones):
    lista_reprobados = []
    for i in range(len(nombres)):
        if calificaciones[i] < 6:
            lista_reprobados.append(nombres[i])
    return lista_reprobados

# Ejemplo
nombres = ["Ana", "Luis", "Pedro", "Marta"]
calif = [8, 5, 9, 4]
print("Reprobados:", reprobados(nombres, calif))
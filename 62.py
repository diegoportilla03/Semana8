def calificacion_final(c1, c2, c3):
    promedio = (c1 + c2 + c3) / 3
    if promedio < 6:
        return f"Promedio {promedio:.2f} → Te vas a extra"
    else:
        return f"Promedio {promedio:.2f} → Aprobado"

# Ejemplo
print(calificacion_final(5, 7, 6))
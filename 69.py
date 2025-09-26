def validar_email(correo):
    if "@" in correo:
        return "Dirección válida"
    else:
        return "Dirección inválida"

# Ejemplo
print(validar_email("usuario@gmail.com"))
print(validar_email("usuario.com"))
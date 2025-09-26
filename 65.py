def factorial(n):
    f = 1
    for i in range(1, n+1):
        f *= i
    return f

def programa():
    lista = []
    while True:
        numero = int(input("Ingrese un número (0 para salir): "))
        if numero == 0:
            break
        lista.append(numero)
        print(f"Factorial de {numero} es {factorial(numero)}")
    print("Cantidad total de números ingresados:", len(lista))

# Ejemplo
programa()
def suma_naturales(n):
    # Caso base
    if n == 1:
        return 1
    # Caso recursivo
    else:
        return n + suma_naturales(n - 1)

# Prueba
numero = 5
print("La suma es:", suma_naturales(numero))
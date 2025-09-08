import random

# Generar lista de 15 números enteros al azar entre 1 y 100
numeros = [random.randint(1, 100) for _ in range(15)]
print(" Lista completa de números:", numeros)

# Crear lista de números pares
pares = [n for n in numeros if n % 2 == 0]

# Crear lista de números impares
impares = [n for n in numeros if n % 2 != 0]

# Mostrar resultados
print(" Números pares:", pares)
print(" Números impares:", impares)
print(f" Cantidad de pares: {len(pares)}")
print(f" Cantidad de impares: {len(impares)}")

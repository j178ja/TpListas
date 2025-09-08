# Lista original con 7 números
numeros = [10, 20, 30, 40, 50, 60, 70]
print(" Lista original:", numeros)

# Rotar una posición hacia la derecha
ultimo = numeros[-1]        # Toma el último elemento
numeros = [ultimo] + numeros[:-1]  # Lo pone al inicio y agrega el resto

print(" Lista rotada hacia la derecha:", numeros)

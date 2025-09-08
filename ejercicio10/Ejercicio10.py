
ventas = []

# Pedir al usuario las ventas de cada producto por día
for i in range(1, 5):
    producto = []
    print(f"\nIngrese las ventas del Producto {i} para cada día de la semana:")
    for j in range(1, 8):
        while True:
            try:
                cantidad = int(input(f"Día {j}: "))
                if cantidad >= 0:
                    producto.append(cantidad)
                    break
                else:
                    print(" La cantidad no puede ser negativa.")
            except ValueError:
                print(" Entrada inválida. Ingrese un número entero.")
    ventas.append(producto)

# Mostrar matriz completa
print("\n Ventas registradas (productos x días):")
for i, producto in enumerate(ventas, start=1):
    print(f"Producto {i}: {producto}")

# Total vendido por cada producto
totales_producto = [sum(producto) for producto in ventas]
print("\n Total vendido por cada producto:")
for i, total in enumerate(totales_producto, start=1):
    print(f"Producto {i}: {total}")

# Total vendido por día
totales_dia = [sum(ventas[p][d] for p in range(4)) for d in range(7)]
dia_mayor_venta = totales_dia.index(max(totales_dia)) + 1
print(f"\n Día con mayores ventas totales: Día {dia_mayor_venta} con {max(totales_dia)} ventas.")

# Producto más vendido en la semana
producto_mas_vendido = totales_producto.index(max(totales_producto)) + 1
print(f" Producto más vendido en la semana: Producto {producto_mas_vendido} con {max(totales_producto)} ventas.")

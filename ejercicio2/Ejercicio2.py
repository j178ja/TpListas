# Crear una lista vacía para los productos
productos = []

# Pedir al usuario que cargue 5 productos
for i in range(1, 6):
    producto = input(f"Ingrese el nombre del producto {i}: ").strip()
    productos.append(producto)

# Mostrar la lista completa
print("\n Lista de productos ingresados:", productos)

# Mostrar la lista ordenada alfabéticamente usando sorted()
productos_ordenados = sorted(productos)
print(" Lista ordenada alfabéticamente:", productos_ordenados)

# Preguntar qué producto desea eliminar
producto_eliminar = input("\nIngrese el nombre del producto que desea eliminar: ").strip()

# Verificar si el producto existe y eliminarlo
if producto_eliminar in productos:
    productos.remove(producto_eliminar)
    print(f" Producto '{producto_eliminar}' eliminado.")
else:
    print(f" El producto '{producto_eliminar}' no se encuentra en la lista.")

# Mostrar la lista actualizada
print(" Lista actualizada de productos:", productos)

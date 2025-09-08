# Lista inicial de estudiantes
estudiantes = ["A", "b", "C", "D", "E", "F", "G", "H"]

print(" Lista de estudiantes presente en clase:", estudiantes)

# Preguntar al usuario qué desea hacer
accion = input("\n¿Desea 'agregar' un nuevo estudiante o 'eliminar' uno existente? ").strip().lower()

if accion == "agregar":
    nuevo = input("Ingrese el nombre del nuevo estudiante: ").strip() #strip elimina espacios en blanco
    estudiantes.append(nuevo)# lo agrega con append
    print(f" Estudiante '{nuevo}' agregado.")
elif accion == "eliminar":
    eliminar = input("Ingrese el nombre del estudiante a eliminar: ").strip()
    if eliminar in estudiantes:
        estudiantes.remove(eliminar)
        print(f" Estudiante '{eliminar}' eliminado.")
    else:
        print(f" El estudiante '{eliminar}' no se encuentra en la lista.")
else:
    print(" Acción no reconocida. No se hicieron cambios.")

# Mostrar lista final
print("\n Lista final de estudiantes:", estudiantes)

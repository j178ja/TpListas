
notas = []

# Pedir al usuario las notas de cada estudiante en 3 materias
for i in range(1, 6):
    estudiante = []
    print(f"\nIngrese las notas del estudiante {i}:")
    for j in range(1, 4):
        while True:
            try:
                nota = float(input(f"Materia {j}: "))
                if 0 <= nota <= 10:
                    estudiante.append(nota)
                    break
                else:
                    print(" La nota debe estar entre 0 y 10.")
            except ValueError:
                print(" Entrada inválida. Ingrese un número.")
    notas.append(estudiante)

# Mostrar la matriz completa
print("\n Matriz de notas (estudiantes x materias):")
for i, estudiante in enumerate(notas, start=1):
    print(f"Estudiante {i}: {estudiante}")

# Promedio de cada estudiante
print("\n Promedio de cada estudiante:")
for i, estudiante in enumerate(notas, start=1):
    promedio = sum(estudiante) / len(estudiante)
    print(f"Estudiante {i}: {promedio:.2f}")

# Promedio de cada materia
print("\n Promedio de cada materia:")
for j in range(3):
    promedio_materia = sum(notas[i][j] for i in range(5)) / 5
    print(f"Materia {j+1}: {promedio_materia:.2f}")

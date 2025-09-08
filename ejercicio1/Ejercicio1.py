# Crear una lista vacía para las notas
notas = []

# Pedir al usuario las notas de 10 estudiantes
for i in range(1, 11):
    while True:
        try:
            nota = float(input(f"Ingrese la nota del estudiante {i}: "))
            if 0 <= nota <= 10:  # Suponiendo que la nota está entre 0 y 10
                notas.append(nota)
                break
            else:
                print(" La nota debe estar entre 0 y 10")
        except ValueError:
            print(" Entrada inválida. Ingrese un número.")

# Mostrar la lista completa
print("\n Lista de notas:", notas)

# Calcular y mostrar el promedio
promedio = sum(notas) / len(notas)
print(f" Promedio de las notas: {promedio:.2f}")

# Indicar la nota más alta y la más baja
nota_max = max(notas)
nota_min = min(notas)
print(f" Nota más alta: {nota_max}")
print(f" Nota más baja: {nota_min}")


# horrible , una porqueria de programa  sin gpt tardaba 10 años en sacarlo correctamente y asi y todo me parece basofia
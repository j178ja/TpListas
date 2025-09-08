
temperaturas = []

# Pedir al usuario las temperaturas de cada día
for i in range(1, 8):
    while True:
        try:
            minima = float(input(f"Ingrese la temperatura mínima del día {i}: "))
            maxima = float(input(f"Ingrese la temperatura máxima del día {i}: "))
            if minima <= maxima:  
                temperaturas.append([minima, maxima])
                break
            else:
                print(" La mínima no puede ser mayor que la máxima. Intente nuevamente.")
        except ValueError:
            print(" Entrada inválida. Ingrese un número.")

# Mostrar la matriz completa
print("\n Temperaturas de la semana (mínima, máxima):")
for i, t in enumerate(temperaturas, start=1):
    print(f"Día {i}: {t}")

# Calcular el promedio de las mínimas y de las máximas
prom_min = sum(t[0] for t in temperaturas) / len(temperaturas)
prom_max = sum(t[1] for t in temperaturas) / len(temperaturas)

print(f"\n Promedio de temperaturas mínimas: {prom_min:.2f}")
print(f" Promedio de temperaturas máximas: {prom_max:.2f}")

# Calcular la amplitud térmica por día y encontrar la mayor
amplitudes = [t[1] - t[0] for t in temperaturas]
max_amplitud = max(amplitudes)
dia_max_amplitud = amplitudes.index(max_amplitud) + 1

print(f"\n Mayor amplitud térmica: {max_amplitud:.2f}°C registrada en el día {dia_max_amplitud}")

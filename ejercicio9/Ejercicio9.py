# Inicializar tablero 3x3 con guiones
tablero = [["-" for _ in range(3)] for _ in range(3)]

# Función para mostrar el tablero
def mostrar_tablero():
    print("\nTablero actual:")
    for fila in tablero:
        print(" | ".join(fila))
    print()

# Función para verificar si hay un ganador
def hay_ganador():
    # Revisar filas y columnas
    for i in range(3):
        if tablero[i][0] == tablero[i][1] == tablero[i][2] != "-":
            return tablero[i][0]
        if tablero[0][i] == tablero[1][i] == tablero[2][i] != "-":
            return tablero[0][i]
    # Revisar diagonales
    if tablero[0][0] == tablero[1][1] == tablero[2][2] != "-":
        return tablero[0][0]
    if tablero[0][2] == tablero[1][1] == tablero[2][0] != "-":
        return tablero[0][2]
    return None

# Función para verificar si el tablero está lleno (empate)
def tablero_lleno():
    return all(celda != "-" for fila in tablero for celda in fila)

# Juego principal
jugador = "X"

while True:
    mostrar_tablero()
    print(f"Turno del jugador {jugador}")
    
    # Pedir fila y columna
    while True:
        try:
            fila = int(input("Ingrese la fila (0-2): "))
            columna = int(input("Ingrese la columna (0-2): "))
            if 0 <= fila <= 2 and 0 <= columna <= 2:
                if tablero[fila][columna] == "-":
                    tablero[fila][columna] = jugador
                    break
                else:
                    print(" Casilla ocupada, elija otra.")
            else:
                print(" Fila y columna deben estar entre 0 y 2.")
        except ValueError:
            print(" Entrada inválida. Ingrese números enteros.")

    # Verificar ganador
    ganador = hay_ganador()
    if ganador:
        mostrar_tablero()
        print(f" ¡Jugador {ganador} gana!")
        break

    # Verificar empate
    if tablero_lleno():
        mostrar_tablero()
        print(" ¡Empate!")
        break

    # Cambiar de jugador
    jugador = "O" if jugador == "X" else "X"

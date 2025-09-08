
import subprocess
import os

from ejercicio6 import Ejercicio6

def ejecutar_archivo(ruta):
    """Ejecuta un archivo Python en otra carpeta"""
    if os.path.exists(ruta):
        subprocess.run(["python", ruta], check=True)
    else:
        print(f" El archivo {ruta} no existe.")

def menu():
    print(" Menú de ejercicios:")
    print("1. Ejercicio 1")
    print("2. Ejercicio 2")
    print("3. Ejercicio 3")
    print("3. Ejercicio 4")
    print("3. Ejercicio 5")
    print("3. Ejercicio 6")
    print("3. Ejercicio 7")
    print("3. Ejercicio 8")
    print("3. Ejercicio 9")
    print("3. Ejercicio 10")
    print("*. Salir")

# Diccionario tipo switch
opciones = {
    "1": "Ejercicio1/Ejercicio1.py",
    "2": "Ejercicio2/Ejercicio2.py",
    "3": "Ejercicio3/Ejercicio3.py"
    "3": "Ejercicio4/Ejercicio4.py"
    "3": "Ejercicio5/Ejercicio5.py"
    "3": "Ejercicio6/Ejercicio6.py"
    "3": "Ejercicio7/Ejercicio7.py"
    "3": "Ejercicio8/Ejercicio8.py"
    "3": "Ejercicio9/Ejercicio9.py"
    "3": "Ejercicio10/Ejercicio10.py"
}

while True:
    menu()
    eleccion = input("Seleccione una opción: ").strip()
    
    if eleccion == "*":
        print(" Saliendo del programa...")
        break
    elif eleccion in opciones:
        ejecutar_archivo(opciones[eleccion])
    else:
        print(" Opción no válida, intente nuevamente.")

# Oscar Daniel Alejandro Lopez Ramirez
# Tulpas Ejercicio

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

nombres = []
edades = []

while True:
    nombre = input("Dime el nombre de un alumno:")
    if nombre != "*":
        nombres.append(nombre)
        edades.append(int(input("Dime su edad:")))
    if nombre == "*": break;

edad_max = max(edades)

print("Alumnos mayores de edad")
print("=======================")
for nombre,edad in zip(nombre,edades):
    if edad >= 18:
        print(nombre)

print("Alumnos mayores")
print("===============")
for nombre,edad in zip(nombre,edades):
    if edad == edad_max:
        print(nombre)

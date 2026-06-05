# Oscar Daniel Alejandro Lopez Ramirez
# Tulpas Ejercicio

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

lista = []
numero = int(input("Introduce un número en la lista:"))
while numero>=0:
    lista.append (numero)
    numero = int(input("Introduce un número en la lista:"))

for numero in lista:
    print(numero," ",end="")
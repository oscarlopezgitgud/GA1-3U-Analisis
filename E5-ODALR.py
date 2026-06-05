# Oscar Daniel Alejandro Lopez Ramirez
# Tulpas Ejercicio

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

import random
lista = []
for indice in range(1,11):
    lista.append(random.randint(1,10))
lista.sort()

for numero in lista:
    print(numero," ",end="")
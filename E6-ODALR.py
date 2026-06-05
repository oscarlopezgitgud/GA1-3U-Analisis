# Oscar Daniel Alejandro Lopez Ramirez
# Tulpas Ejercicio

import pyfiglet
from colorama import init, Fore, Style
init()
titulo = pyfiglet.figlet_format("Oscar")
print(Fore.BLUE + titulo + Style.RESET_ALL)

dias = [31,28,31,30,31,30,31,31,30,31,30,31]
nombre_mes = ["enero","febrero","marzo","abril","mayo","junio",
              "julio","agosto","septiembre","octubre","noviembre","diciembre"]

while True:
    mes = int(input("Introduce un mes (1-12):"))
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes >= 1 and mes <= 12: break
print("El mes de", nombre_mes[mes-1],"tiene", dias[mes-1],"dias.")

#Diccionario8_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

persona = {}
continuar = True

while continuar:
    clave = input(" ¿Que dato desea ingresar? ")
    valor = input(clave + ": ")
    persona[clave] = valor
    print(persona)
    continuar = input("¿Quieres añadir mas informacion? (y/n) ") == "y"
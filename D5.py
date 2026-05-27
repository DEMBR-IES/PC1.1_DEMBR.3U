#Diccionario5_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

frutas = {'Platano': 1.35, 'Manzana': 0.8, 'Pera': 0.85, 'Naranja': 0.7}
fruta = input("¿Que fruta quieres? ").title()

kg = float(input("¿Cuantos Kilos? "))

if fruta in frutas:
    print(kg, 'Kilos de', fruta, 'valen Q.', frutas[fruta]*kg)
else:
    print('Los siento, la fruta', fruta, 'no esta disponible')
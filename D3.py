#Diccionario3_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

monedas  = {'Euro': '€', 'Dollar': '$', 'Yen': '¥'}
monedas ['Quetzal'] = 'Q'

moneda = input("Ingrese una divisa: ")
print(moneda.get(moneda.title(), 'La divisa no esta'))

#//////////////////////////////////////////////////////////////////////////

#if moneda.title() in monedas:
#    print(monedas[moneda.title()])
#else:
#    print('La divisa no esta')
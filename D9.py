#Diccionario9_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

carrito_compra = {}
continuar = True

while continuar:
    item = input("ingrese un articulo: ")
    precio = float(input("ingrese el precio de " + item  + ": "))
    carrito_compra[item] = precio
    continuar = input("¿Desea ingresar mas aticulos (y/n) ") == "y"

coste = 0
print('Lista de la compra ')

for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio

print('Costo total. ', coste)

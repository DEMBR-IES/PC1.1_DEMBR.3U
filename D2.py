#Diccionario2_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

def inventario_producto():

    inventario = {}

    cantidad  = int(input("¿Cuantos productos tecnologicos desea registrar? "))

    for i in range(cantidad):
        print(f'\n  Registro del producto # {i+1}')
        nombre = input("Ingrese el nombre del producto: ")
        stock = int(input("ingres la cantidad disponible: "))
        precio = float(input("Ingrese el precio por unidad (Q:)"))
        inventario[nombre] = {'stock': stock, 'precio': precio}

    print('\n 📦 Inventario de productos tecnologicos: ')
    for producto, datos, in inventario.items():
        print(f" - {producto}: {datos['stock']}, unidades diponibles, Q{datos['precio']:.2f} cada una")

inventario_producto()
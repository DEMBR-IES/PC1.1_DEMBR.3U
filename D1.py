#Diccionario1_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

def registro_empleados():
    empleados = {}

    cantidad = int(input("¿Cuantos empleados desa registrar?: "))

    for i in range(cantidad):
        nombre = input("ingrese el nombre del empleado: ")
        cargo = input("Ingrese el cargo del empleado: ")
        empleados[nombre] = cargo

    print('\n 📋 Listado de Empleados Registrados: ')
    for nombre , cargo  in empleados.items():
        print(f' - {nombre}: {cargo} ')

registro_empleados()
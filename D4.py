#Diccionario4_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

nombre = input("¿Como te llamas? ")
edad =  input("¿cuantos anios tienes? ")
clave = input("¿Cual es tu clave? ")
direccion = input("¿Cual es tu direccion? ")
telefono = input("¿Cual es tu numero telefonico? ")
persona = {'Nombre': nombre, 'Edad': edad, 'Clave': clave,'Direccion': direccion, 'Telefono': telefono}

print(persona['Nombre'], 'tiene', persona['Edad'], 'Anios, su clave es', persona['Clave'],
      'vive en ', persona['Direccion'], 'y su numero telefonico es', persona['Telefono'])
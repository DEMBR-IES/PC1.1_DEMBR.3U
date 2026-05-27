#Diccionario7_DEMBR

#//////////////////////////////////////////////////////////////////////////
import pyfiglet
titulo = pyfiglet.figlet_format("DulceBustamante")
from colorama import init, Fore, Back, Style
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.BLUE + "Texto en color azul")
#//////////////////////////////////////////////////////////////////////////

curso ={'matematicas':6, 'fisica':4, 'quimica':5, 'analisis':10, 'tecnologia':10}

total_creditos = 0

for asignatura, creditos in curso.items():
    print(asignatura, 'tene', creditos, 'creditos')
    total_creditos += creditos

print('numero de total de creditos del curso: ', total_creditos)
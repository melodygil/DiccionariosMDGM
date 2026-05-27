#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()
#Diccionario
persona = {}
continuar = True
#Usamos bucle
while continuar:
    clave = input(Fore.RED +'🪪 ¿Qué dato quieres introducir? ')
    valor = input(clave + ': ')
    persona[clave] = valor
    print(persona)
    continuar = input(Fore.CYAN +'¿Quieres añadir más información (Si/No)? ') == "Si"
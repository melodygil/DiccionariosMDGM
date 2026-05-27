#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()

#Creamos el diccionario
nombre = input(Fore.MAGENTA + '¿Cómo te llamas? ')
edad = input(Fore.MAGENTA +'¿Cuántos años tienes? ')
direccion = input(Fore.MAGENTA +'¿Cuál es tu dirección? ')
telefono = input(Fore.MAGENTA +'¿Cuál es tu número de teléfono? ')
clave = input(Fore.MAGENTA +'¿Cual es tu clave?')

persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono, 'clave': clave}
#Imprimimos
print(persona['nombre'], 'tiene', persona['edad'], 'años, vive en', persona['direccion'], 'y su número de teléfono es', persona['telefono'], 'su clave es', persona['clave'])
#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()
#Creamos el diccionario
meses = {1:'enero', 2:'febrero', 3:'marzo', 4:'abril', 5:'mayo', 6:'junio', 7:'julio', 8:'agosto', 9:'septiembre', 10:'octubre', 11:'noviembre', 12:'diciembre'}
fecha = input(Fore.RED +'Introduce una fecha en formato dd/mm/aaaa: ')
fecha = fecha.split('/')
#Imprimimos
print(fecha[0], Fore.MAGENTA +'de', meses[int(fecha[1])],Fore.MAGENTA + 'de', fecha[2])
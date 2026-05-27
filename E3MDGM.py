#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()

#creamos la direccion
frutas = {'Plátano':1.35, 'Manzana':0.8, 'Pera':0.85, 'Naranja':0.7}
fruta = input(Fore.CYAN +'¿Qué fruta quieres? ').title()
kg = float(input('¿Cuántos kilos? '))

#Usamos if
if fruta in frutas:
    print( kg, Fore.CYAN +'kilos de', fruta, 'valen Q.', frutas[fruta]*kg)
else:
    print(Fore.MAGENTA +"Lo siento, la fruta", fruta, "no está disponible.")
    
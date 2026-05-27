#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()
#Diccionario
carrito_compra = {}
continuar = True
#Agregamos bucle
while continuar:
    item = input(Fore.MAGENTA +'Introduce un artículo: ')
    precio = float(input(Fore.CYAN +'Introduce el precio de ' + item + ': '))
    carrito_compra[item] = precio
    continuar = input(Fore.BLUE +'➕ ¿Quieres añadir artículos a la lista (Si/No)? ') == "Si"
coste = 0
#Imprimimos
print(Fore.CYAN +'📋 Lista de la compra')
for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio
print(Fore.MAGENTA +'🪙 Costo total: ', coste)
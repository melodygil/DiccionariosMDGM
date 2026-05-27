#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()
#Solucion 2
#Creamos el diccionario
monedas = {'Euro': '€', 'Dolar': '$', 'Yen':'¥', 'Quetzal': 'Q'}

#Pedimos que ingrese cuanto cuesta la moneda
moneda = input('Introduce una divisa: ')

#Usamos if e imprimimos
if moneda.title()in monedas:
    print(monedas[moneda.title()])
else:
    print("La divisa no esta. ")

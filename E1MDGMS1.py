#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()

#Solucion 1
#Creamos el diccionario
monedas = {'Euro': '€', 'Dolar': '$', 'Yen':'¥','Quetzal': 'Q'}

#Pedimos que ingrese cuanto cuesta la moneda
moneda = input('Introduce una divisa: ')

#Imprimimos el diccionario
print(monedas.get(moneda.title(), 'la divisa no esta.'))
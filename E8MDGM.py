#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()
# Este programa permite registrar nombres de empleados junto con sus cargos,
# utilizando un diccionario en Python y mostrando la lista final.
# Se define una función llamada 'registro_empleados'
def registro_empleados():
    # Creamos un diccionario vacío para guardar los datos de los empleados
    empleados = {}

    # Solicitamos al usuario cuántos empleados desea registrar
    cantidad = int(input(Fore.BLUE +"¿Cuántos empleados desea registrar? "))

    # Iniciamos un bucle que se repetirá la cantidad de veces que indicó el usuario
    for i in range(cantidad):
        print(Fore.MAGENTA +f"\nRegistro del empleado #{i + 1}")  # Mostramos el número del empleado
        # Solicitamos el nombre del empleado
        nombre = input(Fore.BLUE +"Ingrese el nombre del empleado: ")
        # Solicitamos el cargo que desempeña
        cargo = input(Fore.MAGENTA +"Ingrese el cargo del empleado: ")
        # Agregamos al diccionario usando el nombre como clave y el cargo como valor
        empleados[nombre] = cargo

    # Mostramos el listado completo de empleados con sus cargos
    print("\n📋 Listado de Empleados Registrados:")
    for nombre, cargo in empleados.items():  # Recorremos cada par clave-valor del diccionario
        print(f"- {nombre}: {cargo}")  # Mostramos el nombre del empleado y su cargo


# Llamamos a la función para ejecutar el programa
registro_empleados()
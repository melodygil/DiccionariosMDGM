#MDGM
#Diccionario en python
from colorama import init, Fore, Back, Style
init()

#Creamos el diccionario
# Se agregan los cursos solicitados: 'Análisis de Sistemas': 10 y 'Tecnología': 10
curso = {'➕ Matemáticas': 6, '👨Física': 4, '👨‍🔬Química': 5, '💻 Análisis de Sistemas': 10, '💻Tecnología': 10}
total_creditos = 0
for asignatura, creditos in curso.items():
    print(Fore.CYAN + asignatura, 'tiene', creditos, 'créditos')
    total_creditos += creditos
print(Fore.MAGENTA +'📊Número total de créditos del curso: ', total_creditos)
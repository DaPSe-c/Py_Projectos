#Examen.py

#Situación:
"""Escribe un programa que gestione la información básica de un personaje de  videojuego  utilizando
variables. El programa debe solicitar al usuario el nombre del personaje, su nivel  como  un  número
entero, sus puntos de vida como un número decimal y su estado vital mediante los  valores  "True"  o
"False".

Cada  entrada  debe  convertirse  a  su  tipo  correspondiente,  y  el  estado  debe   interpretarse
correctamente sin importar cómo lo escriba el usuario. Si la entrada del estado  no  es  válida,  el
programa debe mostrar un mensaje de error y asumir que el personaje está muerto. Una  vez  obtenidos
los valores, calcula el poder total multiplicando el nivel por los puntos de vida y muestra toda  la
información en la consola utilizando la funcion "print()" en formato "f-strings"."""

#Programación 
#Variables y soicitud de entrada a usuario
nombre_personaje = input("¿Cómo se llama tu personaje?:")
nivel_personaje = int(input("¿Cuál es el nivel de tu personaje?:"))
puntos_vida = float(input("¿Cuátos puntos de vida tiene?:"))
estado_vital = input("¿Está vivo tu personaje? (True/False):")

#Validación de la variable estado_vital
if (estado_vital == "true" or estado_vital == "True"):
    estado_vital = True #boolean

elif(estado_vital == "false" or estado_vital == "False"):
    estado_vital = False #boolean

else: 
    print("\nParece haber un error, debes elegir alguna de las opciones validas (True/False). Ahora tu personaje se murio debido a tu falta de atención. </3")

#Calculo de poder
poder = nivel_personaje * puntos_vida

#Impresión de resultados
print("\nNombre del personaje:", nombre_personaje)
print("Nivel:", nivel_personaje)
print("Puntos de vida:", puntos_vida)
print("Estado:", estado_vital)
print("Poder:", poder)

print("\n", type(nombre_personaje), type(nivel_personaje), type(puntos_vida), type(estado_vital), type(poder))

#Aquí concluye el exámen, yo no lo propuse, me base del reporsitorio JJ_PYTHON_BOOK. 
#Y he de decir que no estuvo tan complicado :))
#Unicmanete el autocompletado me desajusto un poco, voy a buscar como ignorarlo o quitarlo.
#Variables.py

#1. Introducción
'''
A lo largo de este proceso se hablará de aspectos como dato, información, almacenar y llamar; así como
de otros términos que se discutirán y definirán llegado el momento. Así que tener paciencia al leerlo
y de preferencia, apoyarse de otros recursos. Sin más vamoos :D
'''

#1. Definición
'''
Una variable, es la forma en que se conocen a todas las palabras que usas al programar, que guardan
datos e información. En una analogía: es una caja en la cual metes y empaquetas datos, pueden ser diversos,
de diferentes tipos y pueden tener solo un tipo de dato al mismo tiempo, por lo que para cambiar su contenido
primero se debe vaciar para luego llenarse.

En una definición formal: 

Para conocer su contenido se usa 'print()' para mostrarlo en lo que se conoce como terminal. 
Pero a veces el programador solo se centra en ver codigo y no lo que se imprime, por eso se recomienda que
al declarar una variable seamos lo mas explicitos para que quien lea el código, pueda entenderlo sin ver todo el código.
'''


#2. Declaración, sentencia y tipado
'''
Declarar una variable es propiamente el hecho de introducir un simbolo o un nombre que no sea una
palabra reservada y que además respete las normas de declaración de variables. 

Ej: x, palabra, dias, afirmacion, variable1, etc.

Declarar por si solo no significa nada hasta que se le asigna un valor, el proceso de asignación
se hace solo usando el simbolo igual "=" seguido de la informació que se desea almacenar.

Ej: 
    x = 10
    palabra = 'Hola'
    dias = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
    afirmacion = True
    variable1 = x**2

Veamos como sería:
'''
x = int() #Declaración de variable y de tipo de dato en una sola linea
x = 25 #Asignación d eun valor/dato a la variable

x = [10] #Tipado (la varaible cambia de tipo según su valor, no por su declaración)
print(type(x)) #Salida: <class 'list'>

#Caso 2. Nombra 6 varibles que respeten las reglas de nombramiento de variables en Python e imprimelas
mes = "Agosto" #string
ano = 2026  #int
lugar_favorito = "Cine" #string
buen_animo = True   #boolean
num_hermanos = 5    #int
edad_hermanos = [12, 18, 5] #list

print(mes, ano, lugar_favorito, buen_animo, num_hermanos, edad_hermanos) #Salida: Agosto 2026 Cine True 5 [12, 18, 5]

#Caso 3.  Edita los valores de 3 de las variables anteriores
print("\nOriginal:", ano) #int
ano = 2024 #Cambio de valor
print("Modificado:", ano) #int
#==========
print ("\nOriginal:", mes) #string
mes = "Enero" #Cambio de valor
print("Modificado:", mes) #string
#==========
print("\nOriginal:", lugar_favorito) #string
lugar_favorito = "la playa" #Cambio de valor
print("Modificado:", lugar_favorito) #string
#==========

# NOTA: La variable es como un contenedor, almacena información en la memoria, 
# y a través de llamarla, se accede de vuelta a ese valor. Cuando la variable se
# actualiza, ese valor antiguo se pierde, ya que la posición en a la que accedia esa variable
# modifica su dato.

#Caso 4. Crea 3 variables con valores de distintos tipos de datos y luego imprime el tipo de dato de cada variable
print("Original:", buen_animo) #boolean
print("Original:", num_hermanos) #int
print("Original:", edad_hermanos) #list

#Modificacion a las variables
buen_animo = False
num_hermanos = 19
edad_hermanos= [11, 12, 39, 28, 20, 35, 26, 27, 18, 9, 11, 15, 19, 20, 42, 19, 27, 28, 20]
print("\n",len(edad_hermanos)) #Salida: 19

#Impresion
print("\nModificado:", buen_animo) #boolean
print("Modificado:", num_hermanos) #int
print("Modificado:", edad_hermanos) #list

# Caso 5. Constantes y como SI se pueden modificar, pero no se recomienda hacerlo
PI = 3.1416
print ("\n Constante de pi:", PI)

PI = 3
print("\n Modificado de pi:", PI)

#====================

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
#Ejercicios.py

#Caso 1. Declaración, sentencia y tipado
x = 10 #Declaración y sentencia de asignación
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


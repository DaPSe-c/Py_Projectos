#Arimetica.py

'''
Tabla de operaciones:

Adición         ||  +   ||
Sustracción     ||  -   ||
Multiplicación  ||  *   ||
División        ||  /   ||
Potenciación    ||  **  ||
'''

#El orden de operciones se controla con paréntesis:
print((1+3)-((4/7)**2 + ((9*8)/5)))

#Define tu propia operación desde entrada
#a = input() POR TRABAJAR


# =====================
#Ejercicios.py

#Datos Numéricos
#Los números (al menos en python) son de 3 tipos: enteros, decimales y complejos(real e imaginaria -j)-
#Entero: . -> int = 10 -valores sin decimales (+ -)
#Decimales: . -> float = 10.5 -valores con decimales (+ -)
#Complejos: . -> complex = 10 + 5j -de la forma: a + bj, donde a es la parte real y b es la parte imaginaria. (+ -)

entero1 = 10
entero2 = 7
decimal1 = 4.36
decimal2 = 8.9823
complejo1 = 3 + 8j
complejo2 = -2 - 4.5j

print("Entero 1:", entero1)
print("Entero 2:", entero2)
print("Decimal 1:", decimal1)
print("Decimal 2:", decimal2)
print("Complejo 1:", complejo1)
print("Complejo 2:", complejo2)

#Suma
suma1 = entero1 - entero2 + complejo2
print(f"\n {suma1}")

suma2 = decimal1 + complejo1 + (-decimal2)
print(f"\n {suma2}")

#Multiplicación
multiplicacion1 = entero1 * ((decimal1 + complejo1) / entero1)
print(f"\n {multiplicacion1:.2f}")

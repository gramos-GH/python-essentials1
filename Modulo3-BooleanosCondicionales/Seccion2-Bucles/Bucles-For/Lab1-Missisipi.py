#Laboratorio 1: Missisipi
#Programa que cuenta hasta cinco y muestra "Mississippi" en cada iteración.

import time

# Escribe un bucle for que cuente hasta cinco.
    # Cuerpo del bucle: imprime el número de iteración del bucle y la palabra "Mississippi".
    # Cuerpo del bucle, emplea : time.sleep(1)
for i in range (1, 6):
    print (i , "Mississippi")
    #print(f"{i} Mississippi") #Conversión de tipo de dato (toma la variable i y la convierte en texto)
    time.sleep(1)

# Escribe una función print con el mensaje final.
print("¡Listos o no, aquí voy!")
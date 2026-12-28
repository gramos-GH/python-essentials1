#Laboratorio 1: Número secreto
#El usuario debe adivinar el número secreto introduciendo un número entero.
#Si el número introducido no coincide con el número secreto, se le pedirá al usuario
#que vuelva a intentarlo hasta que adivine correctamente.

secret_number = 777 #Número secreto que el usuario debe adivinar

#Impresión multilínea del mensaje de bienvenida al usuario, explicando las reglas del juego y solicitando que introduzca un número entero para adivinar el número secreto.
print( 
""" 
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Introduce un número entero     |
| y adivina qué número he        |
| elegido para ti.               |
|¿Cuál es el número secreto?     |
+================================+
""")

#Adivinanza del número secreto por parte del usuario, utilizando un bucle while para permitir múltiples intentos hasta que el usuario adivine correctamente el número secreto.
number = int(input("Introduce un número entero: "))

while number != secret_number: #Mientras el número introducido por el usuario no sea igual al número secreto, se ejecutará el bucle.
    print("¡Sigues atrapado en mi bucle! Intenta adivinar el número secreto.\n" )
    number = int(input("Introduce un número entero: "))

print("¡Bien hecho! Has adivinado el número secreto.")
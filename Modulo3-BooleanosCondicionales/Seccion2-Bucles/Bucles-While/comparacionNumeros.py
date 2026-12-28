#Programa que encuentra el número más grande de una serie de números introducidos por el usuario.
#El usuario puede introducir tantos números como desee y finalizar la entrada escribiendo -1.

# Comodín de largest number (se pone negativo para que cualquier número ingresado sea mayor que él)
largest_number = -999999999

# Ingresa el primer valor.
number = int(input("Introduce el primer número de tu serie y escribe -1 para detener: "))

# Si el número no es igual a -1, continuaremos
while number != -1:
    # ¿Es el número introducido más grande que el valor de largest_number?
    if number > largest_number:
        # Sí si, se actualiza largest_number.
        largest_number = number
    # Ingresa el siguiente número.
    number = int(input("Introduce el siguiente número o escribe -1 para detener: "))

# Imprime el número más grande de la serie digitada.
print("El número más grande de tu serie es:", largest_number)


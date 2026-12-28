#Programa que cuenta la cantidad de números pares e impares que se ingresan por teclado.
#El programa termina cuando el usuario ingresa un cero.

odd_numbers = 0 # Contador de números impares
even_numbers = 0 # Contador de números pares
 
# Lee el primer número.
number = int(input("Introduce un número o escribe 0 para detener: "))
 
# 0 termina la ejecución.
while number != 0:
    # Verificar si el número es impar.
    if number % 2 == 1:
        # Incrementar el contador de números impares odd_numbers.
        odd_numbers += 1
    else:
        # Incrementar el contador de números pares even_numbers.
        even_numbers += 1
    # Leer el siguiente número.
    number = int(input("Introduce un número o escribe 0 para detener: "))
 
# Imprimir resultados.
print("\nConteo de números ingresados:")
print("Números impares:", odd_numbers)
print("Números pares:", even_numbers) 
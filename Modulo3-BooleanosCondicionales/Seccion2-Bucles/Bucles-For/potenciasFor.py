#Programa que calcula las potencias de 2 desde 2^0 hasta 2^15

power = 1 # Se inicializa la variable power con el valor de 2^0, que es 1

for expo in range(16):
    print("2 a la potencia de", expo, "es", power)
    power *= 2
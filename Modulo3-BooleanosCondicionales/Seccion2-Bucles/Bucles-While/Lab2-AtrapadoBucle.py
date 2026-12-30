#Laboratorio 2: Atrapado bucle
#Programa que a través de un bucle While le pide continuamente al usuario que ingrese una
#palabra a menos que ingrese "chupacabra" como la palabra output secreta. En ese caso
#el mensaje en pantalla se muestra como "Has dejado el bucle con éxito".

while True:
    word = input("Ingresa una palabra: ")
    if word == "chupacabra":
        print("Has dejado el bucle con éxito.")
        break #Corte de salida del ciclo


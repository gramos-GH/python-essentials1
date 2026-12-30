#Laboratorio 3: Devorador de Vocales
#Programa que retira las vocales de palabras convertidas a mayúsculas ingresadas por el usuario

word = input("Ingresa una palabra para retirarle sus vocales: ")
word = word.upper()

for letter in word:
    if letter == "A" or letter == "E" or letter == "I" or letter == "O" or letter == "U":
        continue
    print(letter)
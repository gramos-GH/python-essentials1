#Laboratorio 4: Devorador de Vocales Mejorado
#Programa que retira las vocales de palabras convertidas a mayúsculas ingresadas por el usuario

word_without_vowels = ""

# Indicar al usuario que ingrese una palabra
# y asignarla a la variable user_word.

user_word = input("Por favor ingrese una palabra: ")
user_word = user_word.upper() #Se convierte la cadena del usuario a mayúsculas

for letter in user_word:
    if letter == "A" or letter == "E" or letter == "I" or letter == "O" or letter == "U":
        continue
    word_without_vowels += letter #Se le asigna cada consonante a la variable de "palabra sin vocales"

# Imprimir la palabra asignada a word_without_vowels.
print(word_without_vowels)
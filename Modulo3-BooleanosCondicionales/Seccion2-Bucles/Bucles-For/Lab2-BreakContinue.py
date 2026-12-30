# break - ejemplo
# Aqui al llegar al tres no lo muestra, solo sale fuera del bucle

print("La instrucción break:")
for i in range(1, 6):
    if i == 3:
        break
    print("Dentro del bucle.", i)
print("Fuera del bucle.")


# continue - ejemplo
#Aquí al llegar al tres, se lo salta y continua con los demás números

print("\nLa instrucción continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print("Dentro del bucle.", i)
print("Fuera del bucle.")
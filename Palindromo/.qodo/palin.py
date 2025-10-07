texto = input("Ingresa tu frase: ")
#Elimina espacios
sinespa = texto.replace(" ", "").lower()
#invierte
invertido = ""
for letra in sinespa:
    invertido = letra + invertido  # Agrega cada letra al inicio

# Comparamos original vs invertida
if sinespa == invertido:
    print("¡Es un palíndromo!")
else:
    print("No es un palíndromo.")



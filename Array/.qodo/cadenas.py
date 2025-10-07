from collections import Counter

print("Te mostraré los elementos repetidos en tu palabra")
texto = input("Ingresa tu palabra: ")

contador = Counter(texto)

only_word = [caracter for caracter, cantidad in contador.items() if cantidad==1]

print("Caracteres únicos: ","".join(only_word))

#hoy aprendí que join es un método de cadenas que sirve para unir elementos de una lista o iteración
#"".join()-> une sin espacios "-".join() une con guiones
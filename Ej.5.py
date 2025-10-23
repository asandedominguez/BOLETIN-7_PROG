frase = str("Python Python Python")
letras = frase.replace(" ","")
vocales = 0
for vocal in letras:
    if vocal in "aeiou":
        vocales+=1
print(f"La frase tiene {vocales} vocales")


frase = input("Ingresa una frase:")
vocales = ["a","e","i","o","u"]
consonantes = ["b","c","d","f","g","h","j","k","l","m","n","ñ","p","q","r","s","t","v","w","x","y","z"]
cv= 0
cc= 0
cs = 0

frase=frase.lower()
for letra in frase:
    if letra in vocales:
        cv += 1
    elif letra in consonantes:
        cc += 1
    elif letra !=" ":
        cs += 1
print(f"La frase tiene {cv} vocales, {cc} consonantes y {cs} símbolos")


parrafo = (input("Ingresa un texto o frase"))
def frecuencia(parrafo):
    parrafo=parrafo.lower()
    for signo in [",",".",";",":","!","?","¡","¿","(",")"]:
        parrafo=parrafo.replace(signo," ")
    palabras=parrafo.split()
    frec = {}
    for palabra in palabras:
        if palabra in frec:
            frec[palabra]+=1
        else:
            frec[palabra]=1


    return frec
resultado =  frecuencia(parrafo)
print("Frecuencia de palabras:", resultado)
with open("saludo1.txt", "w") as archivo:
    archivo.write("Hola, soy la Cami")

# Leer el archivo
with open("saludo1.txt", "r") as archivo:
    contenido = archivo.read()
    print("Contenido del archivo:", contenido)
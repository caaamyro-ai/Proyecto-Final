#Decirle donde esta la carpeta
ruta = "C:\\Users\\camil\\Documents\\Cami\\Documentos 2025\\latinas\\Clases\\Ejercicios python clase 1\\saludo.txt"

#Escribir el archivo
with open (ruta,"w") as archivo:  #"w" es write osea escribir
    archivo.write("Hola, soy la Cami")

with open(ruta,"r") as arc  :    #"r" para read osea leer y arc representa el archivo abierto
    contenido = arc.read()
    print("Contenido del archivo",contenido)
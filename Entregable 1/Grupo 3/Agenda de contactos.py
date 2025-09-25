
def agenda(): 
    agenda = {} 
    while True: 
        print( " Agenda:")
        print("1. Añadir contacto")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Salir")
        opcion = input( "¿Qué quieres hacer?")
       
        if opcion == "1":  
            nombre = input("Ingresa el nombre del contacto: "). strip().title()       
            telefono = input("Ingresa el número de teléfono: ").strip()
            agenda[nombre] = telefono #diccionario con [key] = value
            print(f"Contacto {nombre} agregado.")

        elif opcion == "2":
            nombre = input("Ingresa el nombre del contacto a buscar: ").strip().title() #para que funcionen en la búsqueda
            if nombre in agenda:
                print(f"{nombre}: {agenda[nombre]}") #reviso si el nombre está en la agenda
            else:
                print(f"No se encontró el contacto {nombre}.") #sino, con el else, hago que imprima esto

        elif opcion == "3":
            nombre = input("Ingresa el nombre del contacto a eliminar: ").strip().title()
            if nombre in agenda:
                del agenda[nombre] #del se usa para eliminar
                print(f"Contacto {nombre} eliminado.")
            else:
                print(f"No se encontró el contacto {nombre}.")

        elif opcion == "4":
            print("Saliendo de la agenda...")
            break #para romper el bucle infinito

        else:
            print("Opción no válida. Intenta de nuevo.") #si ingresa otro número no es válida la opción y se imprime esto

agenda()

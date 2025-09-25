num = int(input("Ingrese un número:"))
if num <= 1:
    print("El número no es primo")
elif num == 2:
    print("El número es primo")
else:
    for i in range(2,num):
        if num % i == 0:
            print("El número no es primo")
            break
    else:
        print("El número es primo")
    


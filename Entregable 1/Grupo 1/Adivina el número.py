import random

num_sec = random.randint(1,100)

print("Adivina el número que estoy pensando! Esta entre el 1 y el 100")
adivinado = False
while not adivinado:
    intento = int(input("Ingresa un número:"))
    if intento < num_sec :
       print("El número secreo es mayor que", intento)
    elif intento > num_sec :
       print("El número secreto es menor que", intento)
    else:
       print("Adivinaste!")
       adivinado = True

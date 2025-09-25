número = int(input("Ingresa un número:")) 
fact = 1 
for i in range(1,número+1): 
 fact*=i 
print("El factorial de",número,"es:",fact)
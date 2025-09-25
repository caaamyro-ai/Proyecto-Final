lista= [1,3,9,2,4,8,5,6,7]
def ordburbuja(lista):
    n = len(lista)
    for i in range(n):
        for j in range (0,n-i-1):
            if lista[j]>lista[j+1]:
               lista[j], lista[j+1] = lista [j+1], lista[j]

    return lista 
print(ordburbuja(lista))
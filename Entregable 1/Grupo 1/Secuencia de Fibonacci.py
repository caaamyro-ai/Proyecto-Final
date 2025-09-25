def fibonacci(n):
    a=0
    b=1
    for i in range(n):
        print(a,end=" ")
        c = a + b
        a = b 
        b = c

num = int(input("¿Cuántos números de la serie Fibonacci quieres ver?"))
fibonacci(num)
 
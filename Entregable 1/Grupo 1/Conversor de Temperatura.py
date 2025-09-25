temp = float(input("Ingresa una temperatura:"))
sign = input("Ingresa C si es Celcius o F si es Fahrenheit:")
if sign == "C" or sign == "c": 
    temp = temp*(9/5)+32
    print("La temperatura en Fahrenheit es",temp,"F")
elif sign == "F" or sign == "f":
    temp = (temp-32)*(5/9)
    print("La temperatura en Celcius es",round(temp,2),"°C")
 
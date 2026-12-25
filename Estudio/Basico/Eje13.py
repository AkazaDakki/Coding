##Practico Evalutarivo Ej13


print("Ingrese 3 numeros enteros: ")
a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))
c = int(input("Ingrese el tercer numero: "))

if a > b and a > c:
    if b > c:
        print(f"El orden de los numeros es: {c} - {b} - {a}")
    else:
        print(f"El orden de los numeros es: {b} - {c} - {a}")
elif b > a and b > c:
    if a > c:
        print(f"El orden de los numeros es: {c} - {a} - {b}")
    else:
        print(f"El orden de los numeros es: {a} - {c} - {b}")
else:
    if a > b:
        print(f"El orden de los numeros es: {b} - {a} - {c}")
    else:
        print(f"El orden de los numeros es: {a} - {b} - {c}")
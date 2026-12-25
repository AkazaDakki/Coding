##Practico Evaluativo Ej14


import math

print("ingrese el valor de a, b y c: ")
a = int(input("Ingrese el valor de a: "))
b = int(input("Ingrese el valor de b: "))
c = int(input("Ingrese el valor de c: "))

disc = b**2 - 4*a*c

if disc > 0:
    x1 = (-b + math.sqrt(disc)) / (2*a)
    x2 = (-b - math.sqrt(disc)) / (2*a)
    print("Dos soluciones reales:")
    print("x1 =", x1)
    print("x2 =", x2)
elif disc == 0:
    x = -b / (2*a)
    print("Una solucion real:")
    print("x =", x)
else:
    print("No hay soluciones reales.")

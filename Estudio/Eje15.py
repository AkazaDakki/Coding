##Practico Evaluativo Ej15


print("Ingrese 3 longitudes")
a = float(input("Ingrese la primera longitud: "))
b = float(input("Ingrese la segunda longitud: "))
c = float(input("Ingrese la tercera longitud: "))

if a < b + c and b < a + c and c < a + b:  
    print("Las longitudes pueden formar un triángulo.")
    if a == b == c:
        print("El triángulo es equilátero.")
    elif a == b or b == c or a == c:
        print("El triángulo es isósceles.")
    else:
        print("El triángulo es escaleno.")
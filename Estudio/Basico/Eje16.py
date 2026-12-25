##Practico Evaluativo Ej16


Sueldo=int(input("Ingrese el sueldo: " ))

if Sueldo >= 1 and Sueldo <= 10000:
    print("Esta Exento de Impuestos")

elif Sueldo >= 10001 and Sueldo <= 30000:
    hijos=int(input("Cuantos hijos tiene? "))

    Impuesto = Sueldo * 0.10 - (hijos * 500)

    print(f"El impuesto a pagar es: {Impuesto}")

elif Sueldo >= 30001 and Sueldo <= 60000:
    hijos=int(input("Cuantos hijos tiene? "))

    Impuesto = Sueldo * 0.15 - (hijos * 500)

    print(f"El impuesto a pagar es: {Impuesto}")

elif Sueldo > 60000:
    hijos=int(input("Cuantos hijos tiene? "))

    Impuesto = Sueldo * 0.20 - (hijos * 500)

    print(f"El impuesto a pagar es: {Impuesto}")

else:
    print("Error, Ingreso no valido")
##Practico Evaluativo Ej11

"""
print("Ingrese el monto de compra: ")
monto = float(input())

if monto < 1000:
    print(f"El monto de compra es {monto}")
elif monto >= 1000 and monto < 4999:
    descuento = monto * 0.05
    monto = monto - descuento
    print(f"El monto de compra es: {monto}")
elif monto >= 5000 and monto < 9999:
    descuento = monto * 0.10
    monto = monto - descuento
    print(f"El monto de compra es: {monto}")
else:
    monto >= 10000
    descuento = monto * 0.15
    monto = monto - descuento
    print(f"El monto de compra es: {monto}")
"""
#Improve
monto = float(input("Ingrese el monto de compra: "))

if monto < 1000: print(f"El monto de compra es {monto}")
elif monto >= 1000 and monto < 4999:
    descuento = monto * 0.05
    monto -= descuento
    print(f"El monto de compra es: {monto}")
elif monto >= 5000 and monto < 9999:
    descuento = monto * 0.10
    monto -= descuento
    print(f"El monto de compra es: {monto}")
else:
    descuento = monto * 0.15
    monto -= descuento
    print(f"El monto de compra es: {monto}")
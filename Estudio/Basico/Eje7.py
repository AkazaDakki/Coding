##Practico Evaluativo Ej7

"""
print("Ingrese base del rectángulo:")
base = float(input())

print("Ingrese altura del rectángulo:")
altura = float(input())

if base > 0 and altura > 0:
    area = base * altura
    print("El área del rectángulo es:", area)
else:
    print("La base y la altura no deben ser números negativos o cero.")
"""
#Improve
base = float(input("Ingrese base del rectángulo: "))
altura = float(input("Ingrese altura del rectángulo: "))

if base > 0 and altura > 0: print(f"El área del rectángulo es: {base * altura}") 
else: print("La base y la altura no deben ser números negativos o cero.")
##Practico Evaluativo Ej9

"""
print("Ingrese su peso: ")
kg = float(input())

print("Ingrese su altura: ")
m = float(input())

imc = kg / (m * m)

if imc < 18.5:
    print("Bajo peso")
elif imc >= 18.5 and imc < 25:
    print("Peso normal")
elif imc >= 25 and imc < 30:
    print("Sobrepeso")
else:
    imc >= 30 and imc < 35
    print("Obesidad")
"""

#Improve
kg = float(input("Ingrese su peso (kg): "))
m = float(input("Ingrese su altura (m): "))
imc = kg / (m * m)

if imc < 18.5: print("Bajo peso")
elif imc >= 18.5 and imc < 25: print("Peso normal")
elif imc >= 25 and imc < 30: print("Sobrepeso")
else: print("Obesidad")
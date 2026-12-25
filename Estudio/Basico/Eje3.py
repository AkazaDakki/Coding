##Practico Evaluativo Ej3
"""
print("Por favor, ingresa un numero ")

num1 = int(input())

print("Por favor, ingresa otro numero ")

num2 = int(input())

rest = num1 - num2
mult = num1 * num2
sum = num1 + num2

print(f"La suma de los numeros es: {sum}")
print(f"La resta de los numeros es: {rest}")
print(f"La multiplicacion de los numeros es: {mult}")

if num2!=0 and num1!=0:
    
    div = num1 / num2
    print(f"La division de los numeros es: {div}")

else:
    print("No se acepta el numero 0 para la division")
"""

#Improve

num1 = int(input("Por favor, ingresa un numero "))

num2 = int(input("Por favor, ingresa otro numero "))

print(f"La suma de los numeros es: {num1 + num2}")
print(f"La resta de los numeros es: {num1 - num2}")
print(f"La multiplicacion de los numeros es: {num1 * num2}")
if num2!=0 and num1!=0: print(f"La division de los numeros es: {num1 / num2}")
else: print("No se acepta el numero 0 para la division")

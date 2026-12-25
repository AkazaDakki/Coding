##Practico Evaluativo Ej5

"""
print("Ingrese un numero: ")

num = int(input())

if num %2 == 0:
    print(f"El numero {num} es par")
else:
    print(f"El numero {num} es impar")
"""
#Improve

num = int(input("Ingrese un numero: "))
print(f"El numero {num} es {'par' if num % 2 == 0 else 'impar'}")
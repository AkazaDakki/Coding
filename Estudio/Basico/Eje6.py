##Practico Evaluativo Ej6

"""
print("Ingrese su edad: ")

edad = int(input())

if edad < 18:
    print("Eres menor de edad.")
else:
    print("Eres mayor de edad.")
"""
#Improve

edad = int(input("Ingrese su edad: "))
print(f"{'Eres menor de edad.' if edad < 18 else 'Eres mayor de edad.'}")
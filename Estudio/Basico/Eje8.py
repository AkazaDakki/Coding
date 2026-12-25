##Practico Evaluativo Ej8

"""
print("Ingrese la primera nota")
nota = float(input())

print("Ingrese la segunda nota")
nota = nota + float(input())

print("Ingrese la tercera nota")
nota = nota + float(input())

prom = nota / 3

if prom >= 4:
    print("El alumno aprobó con un promedio de: ", prom)
else:
    print("El alumno reprobó con un promedio de: ", prom)
"""
#Improve
nota1=float(input("Ingrese la primera nota: "))
nota2=float(input("Ingrese la segunda nota: "))
nota3=float(input("Ingrese la tercera nota: "))

prom=(nota1+nota2+nota3)/3
if prom >= 4: print(f"El alumno aprobó con un promedio de: {prom:.1f}")
else: print(f"El alumno reprobó con un promedio de: {prom:.1f}")

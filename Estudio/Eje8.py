##Practico Evaluativo Ej8


print("Ingrese la primera nota")
nota = float(input())

print("Ingrese la segunda nota")
nota = nota + float(input())

print("Ingrese la tercera nota")
nota = nota + float(input())

prom = nota / 3

if promedio >= 4:
    print("El alumno aprobó con un promedio de: ", prom)
else:
    print("El alumno reprobó con un promedio de: ", prom)
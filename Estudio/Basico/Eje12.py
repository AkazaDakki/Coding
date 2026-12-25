##Practico Evaluativo Ej12

"""
print("Ingrese el total de horas trabajadas: ")
horas = int(input())

print("Ingrese la tarifa por hora: ")
tarifa = float(input())

if horas <= 40:

    sueldo = horas * tarifa

    print(f"El sueldo es: {sueldo}")
    print("No hay horas extras registradas")
    print(f"El sueldo total es: {sueldo}")
else:
    horas >= 40

    sueldo = horas * tarifa
    horas_extra = horas - 40
    extra = horas_extra * (tarifa * 2)
    total = (horas * tarifa) + extra

    print(f"El sueldo base es: {sueldo}")
    print(f"Las horas extra son: {horas_extra}")
    print(f"El sueldo total es: {total}")
"""

#Improve
horas = int(input("Ingrese el total de horas trabajadas: "))
tarifa = float(input("Ingrese la tarifa por hora: "))
if horas <= 40:
    sueldo = horas * tarifa
    print(f"El sueldo es: {sueldo}")
    print("No hay horas extras registradas")
    print(f"El sueldo total es: {sueldo}")
else:
    sueldo = horas * tarifa
    horas_extra = horas - 40
    extra = horas_extra * (tarifa * 2)
    total = (horas * tarifa) + extra
    print(f"El sueldo base es: {sueldo}")
    print(f"Las horas extra son: {horas_extra}")
    print(f"El sueldo total es: {total}")
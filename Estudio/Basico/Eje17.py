##Practica Evaluativa Ej17


dia = int(input("Ingrese el dia: "))
mes = int(input("Ingrese el mes: "))
año = int(input("Ingrese el año: "))

""""
if año % 4 == 0 and (año % 100 != 0 or año % 400 == 0):
    if mes >= 1 and mes <= 12 and dia >= 1 and dia <= 31:
        if mes == 2 and dia == 29:
            mes = 3
            dia = 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes in [4, 6, 9, 11] and dia == 30:
            mes = mes + 1
            dia = 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes in [1, 3, 5, 7, 8, 10] and dia == 31:
            mes = mes + 1
            dia = 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes == 12 and dia == 31:
            mes = 1
            dia = 1
            año = año + 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes in [4, 6, 9, 11] and dia > 30 or mes in [1, 3, 5, 7, 8, 10] and dia > 31 or mes == 2 and dia > 29:
            print("Error, fecha inválida.")
    else:
        print("Error, fecha inválida.")
    
elif año % 4 != 0 or (año % 100 == 0 and año % 400 != 0):
    if mes >= 1 and mes <= 12 and dia >= 1 and dia <= 31:
        if mes == 2 and dia == 28:
            mes = 3
            dia = 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes in [4, 6, 9, 11] and dia == 30:
            mes = mes + 1
            dia = 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes in [1, 3, 5, 7, 8, 10] and dia == 31:
            mes = mes + 1
            dia = 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes == 12 and dia == 31:
            mes = 1
            dia = 1
            año = año + 1
            print(f"La fecha es válida, y el dia siguiente es: {dia}/{mes}/{año}")
        elif mes in [4, 6, 9, 11] and dia > 30 or mes in [1, 3, 5, 7, 8, 10] and dia > 31 or mes == 2 and dia > 28:
            print("Error, fecha inválida.")
        else:
            print("Error, fecha inválida.")
    else:
        print("Error, fecha inválida.")
else:
    print("Error, fecha inválida.")

"""

#Improve

if año % 4 == 0 and (año % 100 != 0 or año % 400 == 0):
    dias_febrero = 29
else:
    dias_febrero = 28

if mes < 1 or mes > 12 or dia < 1 or dia > 31:
    print("Error, fecha inválida.")
elif mes == 2 and dia > dias_febrero:
    print("Error, fecha inválida.")
elif mes in [4, 6, 9, 11] and dia > 30:
    print("Error, fecha inválida.")
else:
    sig_dia = dia
    sig_mes = mes
    sig_año = año

 if mes == 2 and dia == dias_febrero:
    sig_dia = 1
    sig_mes = 3
elif mes in [4, 6, 9, 11] and dia == 30:
    sig_dia = 1
    sig_mes = mes + 1
elif mes == 12 and dia == 31:
    sig_dia = 1
    sig_mes = 1
    sig_año = año + 1
elif dia == 31:
    sig_dia = 1
    sig_mes = mes + 1
else:
    sig_dia = dia + 1
print(f"La fecha ingresada es válida.")
print(f"El día siguiente es: {sig_dia}/{sig_mes}/{sig_año}")
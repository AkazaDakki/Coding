##Practica Evaluativa Ej17


dia = int(input("Ingrese el dia: "))
mes = int(input("Ingrese el mes: "))
año = int(input("Ingrese el año: "))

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
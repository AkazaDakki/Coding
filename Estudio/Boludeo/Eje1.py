##Integrado Ej1


saldo = 10000; total_depositos = 0; total_extracciones = 0; cant_depositos = 0; cant_extracciones = 0; opcion = 0

while opcion != 5:
    try:
        print("Bienvenido al cajero automático")
        print("1. Consultar saldo")
        print("2. Depositar")
        print("3. Extraer")
        print("4. Ver historial")
        print("5. Salir")

        opcion = int(input("Seleccione una opción: "))
    except ValueError:
        print("\nError: Solo numeros del 1 al 5.\n")

    
    match opcion:
        case 1:
            print(f"\nSu saldo actual es: {saldo}\n")
        case 2:
            try:
                monto = float(input("Ingrese el monto a depositar: "))
                if monto > 0:
                    saldo += monto
                    total_depositos += monto
                    cant_depositos += 1
                    print(f"\nDepósito exitoso. Su nuevo saldo es: {saldo}\n")
            except ValueError:
                print("\nError: Se deben usar numeros, y el monto no debe ser negativo.\n")
        case 3:
            try:
                monto = float(input("Ingrese el monto a extraer: "))
                if monto % 100 != 0:
                    print("\nError: el monto debe ser multiplo de 100.\n")
                else:
                    if monto < saldo:
                        saldo -= monto
                        total_extracciones += monto
                        cant_extracciones += 1
                        print(f"Extracción exitosa. Su nuevo saldo es: {saldo}\n")
                    else:
                        print("\nError: saldo insuficiente.\n")
            except ValueError:
                print("\nError: Se deben usar numeros, y el monto no debe ser negativo.\n")
            
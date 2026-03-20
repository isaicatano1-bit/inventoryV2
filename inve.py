def validacion():
    numero = int(numero)
    try:
        if not numero.isnumeric:
            print("solo ingresar numeros")
        else:
            print("")

        if numero <=0:
            print("no ingresar numeros negativos")

        else:
            print("")

    except:
        print("")

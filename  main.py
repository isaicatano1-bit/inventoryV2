saldo = 1000
pin_correcto = 1234
#---------------------menu----------------------------
def menu():
 print("----------------------------------------")
 print("--------------BIENVENIDO----------------")
 print("----------------------------------------")
 print("")
 print("menu")
 print("")
 print("")
 print("")
 while True:
    print("1. consultar saldo")
    print("2. retirar")
    print("3. depositar")
    print("4. salir")

    opcion = input("escoja la accion a realizar: ")

    if opcion == "1":
       print("su saldo es", saldo)
    elif opcion == "2":
       retiro()

#autenticacion
def autenticacion():
    for intento in range(3):
        pin_usuario = int(input("Ingrese su pin: "))

        if pin_usuario == pin_correcto:
            print("Bienvenido")
            return True
        else:
            print("PIN incorrecto")

    print("Tarjeta bloqueada")
    return False

def retiro():
   global saldo
   try:
        valor_a_retirar = int(input("Ingrese el valor a retirar: "))

        if valor_a_retirar <= 0:
            print("No se puede retirar un valor negativo")
        elif valor_a_retirar > saldo:
            print("Saldo insuficiente")
        else:
            saldo -= valor_a_retirar
            print("Retiro exitoso")
            print("Saldo actual:", saldo)

   except ValueError:
        print("Debe ingresar un número")
    


       
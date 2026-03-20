saldo = 1000
valor_a_retirar = 0
deposito = 0

print("")
print("-------------bienvenido-------------")
print("")

#menú

print("bienvenido usuario")
print("menú<")
print("1. mostrar saldo") 
print("2. retirar")
print("3. depositar")
print("4. salir")

print("")

opcion = input("elige una opcion: ")

if opcion == "1":
        print("su saldo actual es:",saldo)
        

elif opcion == "2":
        valor_a_retirar = int(input("valor a retirar: "))
        if valor_a_retirar > saldo:
            print("saldo insuficiente")
        elif valor_a_retirar <=0:
             print("no puede retirar numeros negativos")    
        else :
         saldo -= valor_a_retirar 
         print("retiro realizado correctamente")
         print("saldo actual",saldo)

         
         

elif opcion == "3":
       deposito = int(input("valor a depositar: "))
       confirmacion = input("confirma el valor ingresado?: ")
       if deposito <=0:
            print("no se puede depositar un valor negativo")
       elif confirmacion.lower()=="si":
          print("su nuevo saldo es: ",saldo + deposito) 
          
       else:
          print("deposito cancelado")

elif opcion == "4":
       print("gracias por usar el cajero")
     
          


            

saldo = 1000
def retiro():
   valora_a_retirar = input("ingrese el valor a retirar: ")
   while valora_a_retirar <= 0:
      print("no se puede retirar un valor negativo")
      valora_a_retirar = input("ingrese el valor a retirar: ")
      break
   if valora_a_retirar > saldo:
      print("saldo insuficiente")
   try:
      valora_a_retirar = input("ingrese el valor a retirar: ")
      print(valora_a_retirar)
   except ValueError:
       print("debe ingresar un digito")  
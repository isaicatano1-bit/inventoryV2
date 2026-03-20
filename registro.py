print()
print("-------------registro-----------")
print()
print()

personas = int(input("cuantas personas desea ingresar? "))
while personas <1:
    print("el numero de personas no puede ser negativas")
    personas = int(input("cuantas personas desea ingresar? "))

for i in range (personas):
    nombre = input("nombre: ")
    while nombre.isnumeric():
     print("ERROR, solo ingresar letras")
     nombre = input("nombre: ")

while True:
    edad = (input("edad: "))
    if not edad.isdigit():
        print("solo colocar numeros")
        continue
    edad = int(edad)
    if edad < 0:
        print("la edad no puede ser negativa")
    elif edad < 15:
        print("no cumple requisitos")
    else:
        break

conocimiento = (input("¿Tiene conocimientos básicos de computación? (si/no)"))
if edad >=15 and conocimiento == "si":
    print("registrada correctamente")
else:
    print("no cumple los requisitos para registrarse")

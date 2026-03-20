lista = []

def agregar_estudiante():
    id = input("ingrese la id: ")

    #veriificar id
    for estudiante in lista():
       if estudiante["id"] == id:
        print("id ya registrado")
        return
       
    nombre = input("ingrese el nombre del estudiante: ")
    notas = input("ingrese las notas del estudiante: ")

    nuevo_estudiante = {
       "id" : id,
       "nombre" : nombre,
       "Notas" : notas,

    }
    lista.append(nuevo_estudiante)
    print("estudiante agregado correctamente")

def agregar_notas():
   id = input("ingrese la id del estudiante al que desea agregar notas: ")
   for estudiante in lista:
       if estudiante["id"] == id:
           notas = input("ingrese las nuevas notas del estudiante: ")
           estudiante["Notas"] = notas
           print("notas agregadas correctamente")
           return
       
       print("no encontrado")



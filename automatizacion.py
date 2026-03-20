inventario =[]
def ingresar_producto():
    producto = input("ingrese el nombre del producto: ")  

    for producto in inventario:
        if ["nombre"] == producto:
            print("error, producto ya existente")
            return
    print("--------------------")
    precio_producto = float(input("ingrese el precio del producto: "))
    print("------------------")
    cantidad_producto = int(input("ingrese la cantidad a ingresar: "))
    print("-------------------------")
    productos ={
        "nombre": producto,
        "precio": precio_producto,
        "cantidad": cantidad_producto
    }
    inventario.append(producto)
    print("producto agregado correctamente")
    return

def venta():
    producto = input("ingrese el producto a vender: ")
    cantidad_producto = int(input("ingrese la cantidad del producto: "))

    for producto in inventario:
        if producto ["nombre"] == producto:
            if producto["cantidad"] >= cantidad_producto:
                producto["cantidad"] -= cantidad_producto
                

                print("venta realizada correctamente")
                print()
                print("cantidad restante",producto["cantidad"])

            else:
                print("no hay suficiente cantidad en inventario")

    print("producto no encontrado")
    return

print("")
print("                     bienvenido al inventario                               ")    
print("")
print("")
print("")
print("1. agregar producto")
print("2. vender producto")
print("")
opcion = input("escoja la opcion a realizar")



if opcion == "1":
        ingresar_producto()
elif opcion == "2":
        venta()    


    
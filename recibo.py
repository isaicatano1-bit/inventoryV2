nombre_cliente = input("ingrese el nombre del cliente; ")
precio_producto = (input("ingrese el precio del producto: "))
cantidad = (input("ingrese la cantidad comprada: "))
es_vip = input("escribe True si es vip, si no presione ENTER: ")

es_vip = bool(es_vip)
precio_producto = float(precio_producto)
cantidad = int(cantidad)
descuento = 1
subtotal = precio_producto * cantidad
total = subtotal

if es_vip:
    print("Descuento")
    total = subtotal - (subtotal * descuento) /10
else:
    total = subtotal    

print("resumen del programa")
print(("nombre del cliente",nombre_cliente))
print(("precio de producto",precio_producto))
print(("cantidad de producto",cantidad))
print(("es vip?",es_vip))
print(("total a pagar",total))


    
    
        
    
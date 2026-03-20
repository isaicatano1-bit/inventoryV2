import json

inventario = []

# ---------------- FUNCIONES ----------------

def agregar_producto():
    id_producto = input("ID: ")

    # Verificar que no exista el ID
    for producto in inventario:
        if producto["id"] == id_producto:
            print("❌ Error: El ID ya existe.")
            return

    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))

    producto = {
        "id": id_producto,
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }

    inventario.append(producto)
    print("✅ Producto agregado correctamente.")


def actualizar_cantidad():
    id_producto = input("ID del producto a actualizar: ")

    for producto in inventario:
        if producto["id"] == id_producto:
            nueva_cantidad = int(input("Nueva cantidad: "))
            producto["cantidad"] = nueva_cantidad
            print("✅ Cantidad actualizada.")
            return

    print("❌ Producto no encontrado.")


def eliminar_producto():
    id_producto = input("ID del producto a eliminar: ")

    for producto in inventario:
        if producto["id"] == id_producto:
            inventario.remove(producto)
            print("✅ Producto eliminado.")
            return

    print("❌ Producto no encontrado.")


def mostrar_inventario():
    if not inventario:
        print("Inventario vacío.")
        return

    print("\n📦 Inventario ordenado por precio (menor a mayor):")
    for producto in sorted(inventario, key=lambda x: x["precio"]):
        print(producto)

    print("\n📦 Inventario ordenado por cantidad (mayor a menor):")
    for producto in sorted(inventario, key=lambda x: x["cantidad"], reverse=True):
        print(producto)


def valor_total():
    total = sum(p["precio"] * p["cantidad"] for p in inventario)
    print(f"💰 Valor total del inventario: {total}")


def guardar_datos():
    with open("inventario.json", "w") as archivo:
        json.dump(inventario, archivo)
    print("💾 Datos guardados.")


def cargar_datos():
    global inventario
    try:
        with open("inventario.json", "r") as archivo:
            inventario = json.load(archivo)
        print("📂 Datos cargados.")
    except FileNotFoundError:
        print("No hay archivo previo.")


# ---------------- MENÚ ----------------

cargar_datos()

while True:
    print("\n1. Agregar producto")
    print("2. Actualizar cantidad")
    print("3. Eliminar producto")
    print("4. Mostrar inventario")
    print("5. Valor total")
    print("6. Guardar y salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        actualizar_cantidad()
    elif opcion == "3":
        eliminar_producto()
    elif opcion == "4":
        mostrar_inventario()
    elif opcion == "5":
        valor_total()
    elif opcion == "6":
        guardar_datos()
        print("👋 Saliendo del programa...")
        break
    else:
        print("❌ Opción inválida.")
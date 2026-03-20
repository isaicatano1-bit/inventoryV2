#inventario

import json




class Producto:
    def __init__(self, id, nombre, precio, cantidad):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "cantidad": self.cantidad
        }

    def __str__(self):
        return f"ID: {self.id} | Nombre: {self.nombre} | Precio: ${self.precio:.2f} | Cantidad: {self.cantidad}"


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        if any(p.id == producto.id for p in self.productos):
            raise ValueError("Ya existe un producto con ese ID.")
        self.productos.append(producto)

    def eliminar_producto(self, id):
        for p in self.productos:
            if p.id == id:
                self.productos.remove(p)
                return
        raise ValueError("Producto no encontrado.")

    def actualizar_producto(self, id, precio=None, cantidad=None):
        for p in self.productos:
            if p.id == id:
                if precio is not None:
                    if precio < 0:
                        raise ValueError("El precio no puede ser negativo.")
                    p.precio = precio
                if cantidad is not None:
                    if cantidad < 0:
                        raise ValueError("La cantidad no puede ser negativa.")
                    p.cantidad = cantidad
                return
        raise ValueError("Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        # Comprensión de listas
        resultados = [p for p in self.productos if nombre.lower() in p.nombre.lower()]
        return resultados

    def mostrar_inventario(self):
        if not self.productos:
            print("Inventario vacío.")
        for p in self.productos:
            print(p)

    def ordenar_por_precio(self):
        self.productos.sort(key=lambda p: p.precio)

    def ordenar_por_cantidad(self):
        self.productos.sort(key=lambda p: p.cantidad)

    def guardar_en_archivo(self, archivo):
        try:
            with open(archivo, "w") as f:
                json.dump([p.to_dict() for p in self.productos], f, indent=4)
        except Exception as e:
            print("Error al guardar:", e)

    def cargar_desde_archivo(self, archivo):
        try:
            with open(archivo, "r") as f:
                datos = json.load(f)
                self.productos = [
                    Producto(d["id"], d["nombre"], d["precio"], d["cantidad"])
                    for d in datos
                ]
        except FileNotFoundError:
            print("Archivo no encontrado.")
        except json.JSONDecodeError:
            print("Error: formato JSON inválido.")
        except Exception as e:
            print("Error al cargar:", e)


def menu():
    inventario = Inventario()

    while True:
        print("\n--- MENÚ INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Mostrar inventario")
        print("6. Ordenar por precio")
        print("7. Ordenar por cantidad")
        print("8. Guardar en archivo")
        print("9. Cargar desde archivo")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                id = input("ID: ")
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                producto = Producto(id, nombre, precio, cantidad)
                inventario.agregar_producto(producto)

            elif opcion == "2":
                id = input("ID del producto a eliminar: ")
                inventario.eliminar_producto(id)

            elif opcion == "3":
                id = input("ID del producto a actualizar: ")
                precio = input("Nuevo precio (enter para omitir): ")
                cantidad = input("Nueva cantidad (enter para omitir): ")

                precio = float(precio) if precio else None
                cantidad = int(cantidad) if cantidad else None

                inventario.actualizar_producto(id, precio, cantidad)

            elif opcion == "4":
                nombre = input("Nombre a buscar: ")
                resultados = inventario.buscar_por_nombre(nombre)
                for p in resultados:
                    print(p)

            elif opcion == "5":
                inventario.mostrar_inventario()

            elif opcion == "6":
                inventario.ordenar_por_precio()
                print("Inventario ordenado por precio.")

            elif opcion == "7":
                inventario.ordenar_por_cantidad()
                print("Inventario ordenado por cantidad.")

            elif opcion == "8":
                archivo = input("Nombre del archivo: ")
                inventario.guardar_en_archivo(archivo)

            elif opcion == "9":
                archivo = input("Nombre del archivo: ")
                inventario.cargar_desde_archivo(archivo)

            elif opcion == "0":
                print("Saliendo...")
                break

            else:
                print("Opción inválida.")

        except ValueError as e:
            print("Error:", e)
        except Exception as e:
            print("Error inesperado:", e)


if __name__ == "__main__":
    menu()
            




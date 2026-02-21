from modelos.producto import Producto
from servicios.inventario import Inventario

def menu():
    # Se crea la instancia del inventario (esto carga el archivo automáticamente)
    inv = Inventario()
    
    while True:
        print("\n--- SISTEMA DE GESTIÓN DE INVENTARIOS ---")
        print("1. Añadir Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Buscar Producto")
        print("5. Listar Inventario")
        print("6. Salir")
        
        op = input("Seleccione una opción: ")

        if op == "1":
            id_p = input("ID: ")
            nom = input("Nombre: ")
            try:
                cant = int(input("Cantidad: "))
                prec = float(input("Precio: "))
                inv.añadir_producto(Producto(id_p, nom, cant, prec))
            except ValueError:
                print("Error: Cantidad y Precio deben ser números.")

        elif op == "2":
            id_p = input("Ingrese el ID del producto a eliminar: ")
            inv.eliminar_producto(id_p)

        elif op == "3":
            id_p = input("ID del producto a actualizar: ")
            try:
                cant = input("Nueva Cantidad (deje vacío para no cambiar): ")
                prec = input("Nuevo Precio (deje vacío para no cambiar): ")
                
                # Convertimos solo si el usuario escribió algo
                c = int(cant) if cant != "" else None
                p = float(prec) if prec != "" else None
                
                if inv.actualizar_producto(id_p, c, p):
                    print("Actualización realizada.")
                else:
                    print("No se encontró el producto.")
            except ValueError:
                print("Error: Ingrese valores numéricos válidos.")

        elif op == "4":
            busqueda = input("Nombre a buscar: ")
            res = inv.buscar_producto(busqueda)
            if res:
                for p in res:
                    print(p)
            else:
                print("No se encontraron resultados.")

        elif op == "5":
            inv.mostrar_inventario()

        elif op == "6":
            print("Saliendo del sistema...")
            break
        
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    menu()
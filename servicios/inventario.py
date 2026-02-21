from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []
        self.archivo = "inventario.txt"
        # Requisito 2: Carga automática al iniciar
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """Carga los datos del archivo txt al iniciar."""
        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    datos = linea.strip().split(",")
                    if len(datos) == 4:
                        p = Producto(datos[0], datos[1], int(datos[2]), float(datos[3]))
                        self.productos.append(p)
            print("--- Inventario cargado desde archivo ---")
        except FileNotFoundError:
            # Requisito 3: Si no existe, lo crea vacío
            print("--- Archivo no encontrado. Se creará uno nuevo. ---")
            open(self.archivo, "w").close()

    def guardar_en_archivo(self):
        """Guarda la lista actual en el archivo txt."""
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    f.write(f"{p.id},{p.nombre},{p.cantidad},{p.precio}\n")
            # Requisito 4: Notificación de éxito
            print("--- Éxito: Datos guardados en el archivo ---")
        except Exception as e:
            print(f"--- Error al guardar: {e} ---")

    def añadir_producto(self, producto):
        self.productos.append(producto)
        print("Producto añadido.")
        self.guardar_en_archivo() # Requisito 1: Reflejar cambios

    def eliminar_producto(self, id_p):
        self.productos = [p for p in self.productos if p.id != id_p]
        print(f"Producto {id_p} eliminado.")
        self.guardar_en_archivo()

    def actualizar_producto(self, id_p, cant=None, prec=None):
        for p in self.productos:
            if p.id == id_p:
                if cant is not None: p.cantidad = cant
                if prec is not None: p.precio = prec
                print(f"Producto {id_p} actualizado.")
                self.guardar_en_archivo()
                return True
        return False

    def buscar_producto(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            print("\n--- Lista de Inventario ---")
            for p in self.productos:
                print(p)
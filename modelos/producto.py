class Producto:
    def __init__(self, id_prod, nombre, cantidad, precio):
        self.__id = id_prod
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    @property
    def id(self): return self.__id
    @property
    def nombre(self): return self.__nombre
    @property
    def cantidad(self): return self.__cantidad
    @cantidad.setter
    def cantidad(self, v): self.__cantidad = v
    @property
    def precio(self): return self.__precio
    @precio.setter
    def precio(self, v): self.__precio = v

    def __str__(self):
        return f"ID: {self.__id} | Nombre: {self.__nombre} | Stock: {self.__cantidad} | Precio: ${self.__precio}"
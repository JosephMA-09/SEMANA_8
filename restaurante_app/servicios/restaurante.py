from typing import List
from restaurante_app.modelos.producto import Producto
from restaurante_app.modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos: List[Producto] = []
        self.clientes: List[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        if any(p.codigo == producto.codigo for p in self.productos):
            print("⚠️ Código de producto ya registrado.")
            return False
        self.productos.append(producto)
        return True

    def listar_productos(self):
        for p in self.productos:
            print(p.mostrar_informacion())

    def registrar_cliente(self, cliente: Cliente) -> bool:
        if any(c.identificacion == cliente.identificacion for c in self.clientes):
            print("⚠️ Identificación de cliente ya registrada.")
            return False
        self.clientes.append(cliente)
        return True

    def listar_clientes(self):
        for c in self.clientes:
            print(c.mostrar_informacion())

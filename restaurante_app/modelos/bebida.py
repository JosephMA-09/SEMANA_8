from dataclasses import dataclass
from .producto import Producto

@dataclass
class Bebida(Producto):
    tamaño: str
    envase: str

    def mostrar_informacion(self) -> str:
        return (f"[{self.codigo}] {self.nombre} - {self.categoria} - ${self.precio:.2f} "
                f"(Tamaño: {self.tamaño}, Envase: {self.envase})")

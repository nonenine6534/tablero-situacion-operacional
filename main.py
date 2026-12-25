"""Tablero de situación operacional: Resume estado de unidades y alertas de un ejercicio simulado."""
from dataclasses import dataclass, field

@dataclass
class Registro:
    nombre: str
    cantidad: int
    estado: str = "disponible"

@dataclass
class Gestor:
    registros: list = field(default_factory=list)
    def agregar(self, nombre, cantidad):
        self.registros.append(Registro(nombre, cantidad))
    def retirar(self, nombre, cantidad):
        for r in self.registros:
            if r.nombre == nombre and r.cantidad >= cantidad:
                r.cantidad -= cantidad
                if r.cantidad == 0: r.estado = "agotado"
                return True
        return False
    def resumen(self):
        total = sum(r.cantidad for r in self.registros)
        print(f"Total registrado: {total}")
        for r in self.registros:
            print(f"- {r.nombre}: {r.cantidad} ({r.estado})")
        return total

if __name__ == "__main__":
    g = Gestor()
    g.agregar("Elemento A", 24); g.agregar("Elemento B", 12); g.agregar("Elemento C", 7)
    print("Retiro válido:", g.retirar("Elemento A", 4))
    print("Retiro inválido:", g.retirar("Elemento C", 99))
    g.resumen()

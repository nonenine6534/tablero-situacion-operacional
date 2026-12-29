"""Tablero de situación operacional: unidades y alertas de un ejercicio."""
from dataclasses import dataclass, field

ESTADOS = ("operativa", "en_tarea", "fuera_de_servicio")
SEVERIDADES = ("baja", "media", "alta", "critica")

@dataclass
class Unidad:
    nombre: str
    estado: str = "operativa"

@dataclass
class Alerta:
    descripcion: str
    severidad: str
    atendida: bool = False

@dataclass
class Tablero:
    unidades: list = field(default_factory=list)
    alertas: list = field(default_factory=list)
    def agregar_unidad(self, nombre, estado="operativa"):
        if estado not in ESTADOS:
            raise ValueError(f"estado no válido: {estado}")
        self.unidades.append(Unidad(nombre, estado))
    def agregar_alerta(self, descripcion, severidad):
        if severidad not in SEVERIDADES:
            raise ValueError(f"severidad no válida: {severidad}")
        self.alertas.append(Alerta(descripcion, severidad))
    def atender(self, descripcion):
        for a in self.alertas:
            if a.descripcion == descripcion and not a.atendida:
                a.atendida = True; return True
        return False
    def porcentaje_operativas(self):
        if not self.unidades:
            return 0.0
        ok = sum(1 for u in self.unidades if u.estado != "fuera_de_servicio")
        return round(100 * ok / len(self.unidades), 1)
    def alertas_pendientes(self, severidad=None):
        return [a for a in self.alertas if not a.atendida
                and (severidad is None or a.severidad == severidad)]
    def nivel(self):
        if self.alertas_pendientes("critica"):
            return "critico"
        if self.alertas_pendientes("alta") or self.porcentaje_operativas() < 50:
            return "atencion"
        return "normal"

def demo():
    t = Tablero()
    t.agregar_unidad("Unidad Alfa"); t.agregar_unidad("Unidad Bravo", "en_tarea")
    t.agregar_unidad("Unidad Charlie", "fuera_de_servicio"); t.agregar_unidad("Unidad Delta")
    t.agregar_alerta("Radio sin respuesta", "alta")
    t.agregar_alerta("Ruta cortada por lluvia", "critica")
    t.agregar_alerta("Reponer baterías", "baja")
    return t

if __name__ == "__main__":
    t = demo()
    print(f"Unidades disponibles: {t.porcentaje_operativas()}%  Nivel: {t.nivel()}")
    for a in t.alertas_pendientes():
        print(f"- [{a.severidad}] {a.descripcion}")

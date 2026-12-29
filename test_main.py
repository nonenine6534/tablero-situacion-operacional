from main import Tablero, demo

def test_porcentaje_y_nivel():
    t = demo()
    assert t.porcentaje_operativas() == 75.0
    assert t.nivel() == "critico"

def test_atender_baja_el_nivel():
    t = demo()
    assert t.atender("Ruta cortada por lluvia") is True
    assert t.nivel() == "atencion"  # queda la alerta alta
    assert t.atender("no existe") is False

def test_validacion():
    t = Tablero()
    for fn in (lambda: t.agregar_unidad("X", "volando"),
               lambda: t.agregar_alerta("Y", "urgentisima")):
        try:
            fn(); assert False
        except ValueError:
            pass

def test_vacio():
    t = Tablero()
    assert t.porcentaje_operativas() == 0.0 and t.nivel() == "atencion"

if __name__ == "__main__":
    test_porcentaje_y_nivel(); test_atender_baja_el_nivel()
    test_validacion(); test_vacio()
    print("4 pruebas OK")

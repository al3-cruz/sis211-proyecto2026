import pytest

from src.grafo_derivaciones import GrafoDerivaciones


def test_servicio_no_registrado():
    g = GrafoDerivaciones()
    with pytest.raises(KeyError, match="Servicio no registrado"):
        g.hay_camino("NoExiste", "Tampoco")


def test_sin_derivaciones_no_hay_camino():
    g = GrafoDerivaciones()
    g.agregar_servicio("Admision")
    g.agregar_servicio("Cardiologia")
    # Hay servicios, pero ninguna derivación: no hay camino.
    assert g.hay_camino("Admision", "Cardiologia") is False


def test_servicio_inalcanzable():
    g = GrafoDerivaciones()
    g.agregar_derivacion("Admision", "Cardiologia")
    g.agregar_servicio("Oncologia")  # aislado, sin derivaciones
    assert g.hay_camino("Admision", "Cardiologia") is True
    assert g.hay_camino("Admision", "Oncologia") is False


def test_camino_indirecto():
    g = GrafoDerivaciones()
    g.agregar_derivacion("Admision", "Cardiologia")
    g.agregar_derivacion("Cardiologia", "Cirugia")
    assert g.hay_camino("Admision", "Cirugia") is True


def test_derivaciones_ramificadas_convergen():
    g = GrafoDerivaciones()
    g.agregar_derivacion("Admision", "Cardiologia")
    g.agregar_derivacion("Admision", "Oncologia")
    g.agregar_derivacion("Cardiologia", "Cirugia")
    g.agregar_derivacion("Oncologia", "Cirugia")

    assert g.hay_camino("Admision", "Cirugia") is True
import pytest

from fiado import validar_valor_fiado, puede_fiar, costo_domicilio


@pytest.mark.parametrize(
    "valor, esperado, comentario",
    [
        (1, None, "Primer entero positivo permitido"),
        (10000, None, "Monto positivo habitual"),
    ],
)
def test_validar_valor_fiado_acepta_positivos(valor, esperado, comentario):
    assert validar_valor_fiado(valor) is esperado


@pytest.mark.parametrize(
    "valor, comentario",
    [
        (0, "Cero no es un valor positivo"),
        (-1, "Negativo inmediatamente debajo del límite válido"),
        (-500, "Monto negativo"),
    ],
)
def test_validar_valor_fiado_rechaza_no_positivos(valor, comentario):
    with pytest.raises(ValueError, match="El valor debe ser positivo"):
        validar_valor_fiado(valor)


@pytest.mark.parametrize(
    "saldo, cupo, valor, esperado, comentario",
    [
        (0, 50000, 10000, True, "Saldo cero y nuevo saldo por debajo del cupo"),
        (40000, 50000, 10000, True, "Límite: nuevo saldo exactamente igual al cupo"),
        (40001, 50000, 10000, False, "Nuevo saldo un peso por encima del cupo"),
        (49999, 50000, 1, True, "Último peso que deja el saldo justo en el cupo"),
        (50000, 50000, 1, False, "Cupo ya agotado antes de la operación"),
    ],
)
def test_puede_fiar_particiones_y_limites(saldo, cupo, valor, esperado, comentario):
    assert puede_fiar(saldo, cupo, valor) is esperado


def test_puede_fiar_rechaza_valor_cero():
    with pytest.raises(ValueError, match="El valor debe ser positivo"):
        puede_fiar(10000, 50000, 0)


def test_puede_fiar_rechaza_valor_negativo():
    with pytest.raises(ValueError, match="El valor debe ser positivo"):
        puede_fiar(10000, 50000, -1)


@pytest.mark.parametrize(
    "compra, distancia, esperado, comentario",
    [
        (30000, 2, 0, "Ambos umbrales alcanzados: domicilio gratis"),
        (30000, 2.01, 3000, "Compra alcanza mínimo, distancia supera 2 km"),
        (29999, 2, 3000, "Distancia alcanza máximo gratis, compra queda un peso debajo"),
        (29999, 2.01, 3000, "Ninguna de las dos condiciones de gratuidad se cumple"),
        (50000, 5, 3000, "Límite de cobertura de 5 km incluido"),
        (50000, 5.01, None, "Primer tramo fuera de cobertura"),
        (0, 0, 3000, "Compra menor al mínimo, incluso con distancia cero"),
    ],
)
def test_costo_domicilio_tabla_decision_y_limites(compra, distancia, esperado, comentario):
    assert costo_domicilio(compra, distancia) == esperado


def test_costo_domicilio_rechaza_distancia_negativa():
    with pytest.raises(ValueError, match="La distancia no puede ser negativa"):
        costo_domicilio(50000, -0.01)

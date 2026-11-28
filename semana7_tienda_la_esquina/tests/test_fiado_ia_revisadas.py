"""Casos sugeridos inicialmente por IA, corregidos y revisados."""
import pytest
from fiado import puede_fiar, costo_domicilio


@pytest.mark.parametrize(
    "saldo, cupo, valor, esperado, comentario",
    [
        (0, 50000, 10000, True, "Cliente sin deuda"),
        (45000, 50000, 10000, False, "El nuevo saldo supera el cupo"),
        (40000, 50000, 10000, True, "El nuevo saldo queda exactamente en el cupo"),
        (1000, 50000, 2000, True, "Resultado booleano esperado, no solo no-None"),
    ],
)
def test_casos_iniciales_de_fiado_revisados(saldo, cupo, valor, esperado, comentario):
    assert puede_fiar(saldo, cupo, valor) is esperado


def test_domicilio_gratis_en_limite_de_dos_km():
    assert costo_domicilio(30000, 2) == 0


def test_domicilio_sin_cobertura():
    assert costo_domicilio(50000, 5.01) is None


def test_error_de_distancia_tiene_tipo_exacto():
    with pytest.raises(ValueError):
        costo_domicilio(50000, -1)

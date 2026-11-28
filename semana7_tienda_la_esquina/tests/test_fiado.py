import pytest
from fiado import validar_valor_fiado, puede_fiar, costo_domicilio

@pytest.mark.parametrize("valor", [1, 10000])
def test_validar_valor_fiado_acepta_positivos(valor):
    assert validar_valor_fiado(valor) is None

@pytest.mark.parametrize("valor", [0, -1, -500])
def test_validar_valor_fiado_rechaza_no_positivos(valor):
    with pytest.raises(ValueError, match="El valor debe ser positivo"):
        validar_valor_fiado(valor)

@pytest.mark.parametrize("saldo,cupo,valor,esperado", [(0,50000,10000,True),(40000,50000,10000,True),(40001,50000,10000,False),(49999,50000,1,True),(50000,50000,1,False)])
def test_puede_fiar_particiones_y_limites(saldo,cupo,valor,esperado):
    assert puede_fiar(saldo,cupo,valor) is esperado

def test_puede_fiar_rechaza_valor_cero():
    with pytest.raises(ValueError):
        puede_fiar(10000,50000,0)

def test_puede_fiar_rechaza_valor_negativo():
    with pytest.raises(ValueError):
        puede_fiar(10000,50000,-1)

@pytest.mark.parametrize("compra,distancia,esperado", [(30000,2,0),(30000,2.01,3000),(29999,2,3000),(29999,2.01,3000),(50000,5,3000),(50000,5.01,None),(0,0,3000)])
def test_costo_domicilio_tabla_decision_y_limites(compra,distancia,esperado):
    assert costo_domicilio(compra,distancia) == esperado

def test_costo_domicilio_rechaza_distancia_negativa():
    with pytest.raises(ValueError):
        costo_domicilio(50000,-0.01)

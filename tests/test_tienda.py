import pytest

from tienda import (
    agregar_al_carrito,
    buscar_cliente,
    cambiar_precio,
    conectar,
    guardar_usuario,
    productos_por_pedir,
)


@pytest.fixture
def con():
    conexion = conectar()
    conexion.execute("INSERT INTO clientes VALUES (1, 'Ana', '3001112233', 12000)")
    conexion.execute("INSERT INTO clientes VALUES (2, 'Luis', '3104445566', 3500)")
    conexion.execute("INSERT INTO productos VALUES (7, 'Gaseosa 1,5 L', 4000, 4, 5)")
    conexion.execute("INSERT INTO productos VALUES (8, 'Arroz 500 g', 2500, 20, 10)")
    return conexion


def test_buscar_cliente_existente(con):
    assert buscar_cliente(con, "Ana")[0][1] == "Ana"


def test_buscar_cliente_inexistente(con):
    assert buscar_cliente(con, "Pedro") == []


def test_buscar_cliente_no_ejecuta_sql_inyectado(con):
    assert buscar_cliente(con, "' OR 1=1 --") == []


def test_guardar_usuario(con):
    guardar_usuario(con, "marta", "secreta123", "administradora")
    fila = con.execute("SELECT usuario, huella, rol FROM usuarios").fetchone()
    assert fila[0] == "marta"
    assert fila[2] == "administradora"
    sal, huella = fila[1].split(":")
    assert len(bytes.fromhex(sal)) == 16
    assert len(bytes.fromhex(huella)) == 64


def test_guardar_usuario_usa_sales_distintas(con):
    guardar_usuario(con, "marta", "secreta123", "administradora")
    guardar_usuario(con, "ana", "secreta123", "vendedora")
    huellas = con.execute("SELECT huella FROM usuarios").fetchall()
    assert huellas[0][0] != huellas[1][0]


def test_cambiar_precio(con):
    cambiar_precio(con, {"usuario": "marta", "rol": "administradora"}, 7, 4200)
    assert (
        con.execute("SELECT precio FROM productos WHERE id = 7").fetchone()[0] == 4200
    )


def test_cambiar_precio_rechaza_usuario_no_administrador(con):
    with pytest.raises(PermissionError):
        cambiar_precio(con, {"usuario": "luis", "rol": "vendedor"}, 7, 1)

    assert (
        con.execute("SELECT precio FROM productos WHERE id = 7").fetchone()[0] == 4000
    )


def test_productos_por_pedir(con):
    assert productos_por_pedir(con) == ["Gaseosa 1,5 L"]


def test_agregar_al_carrito_no_comparte_carritos_por_defecto():
    primer_carrito = agregar_al_carrito("Arroz")
    segundo_carrito = agregar_al_carrito("Fríjol")

    assert primer_carrito == ["Arroz"]
    assert segundo_carrito == ["Fríjol"]

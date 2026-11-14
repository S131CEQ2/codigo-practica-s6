import hashlib
import os
import sqlite3


def conectar(ruta: str = ":memory:") -> sqlite3.Connection:
    """Abre la base de datos de la tienda y crea sus tablas si no existen."""
    conexion = sqlite3.connect(ruta)
    conexion.execute(
        """
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            telefono TEXT,
            saldo_fiado INTEGER
        )
        """
    )
    conexion.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            usuario TEXT PRIMARY KEY,
            huella TEXT,
            rol TEXT
        )
        """
    )
    conexion.execute(
        """
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            precio INTEGER,
            existencias INTEGER,
            minimo INTEGER
        )
        """
    )
    return conexion


def buscar_cliente(conexion: sqlite3.Connection, nombre: str) -> list[tuple]:
    """Devuelve los clientes cuyo nombre coincide exactamente con la búsqueda."""
    return conexion.execute(
        "SELECT * FROM clientes WHERE nombre = ?", (nombre,)
    ).fetchall()


def guardar_usuario(
    conexion: sqlite3.Connection, usuario: str, contrasena: str, rol: str
) -> None:
    """Guarda el usuario con una huella scrypt y una sal aleatoria."""
    sal = os.urandom(16)
    huella = hashlib.scrypt(
        contrasena.encode("utf-8"),
        salt=sal,
        n=2**14,
        r=8,
        p=1,
    )
    valor_almacenado = f"{sal.hex()}:{huella.hex()}"
    conexion.execute(
        "INSERT INTO usuarios (usuario, huella, rol) VALUES (?, ?, ?)",
        (usuario, valor_almacenado, rol),
    )


def cambiar_precio(
    conexion: sqlite3.Connection,
    usuario: dict[str, str],
    producto_id: int,
    precio: int,
) -> None:
    """Cambia el precio solo si el usuario tiene el rol de administradora."""
    if usuario.get("rol") != "administradora":
        raise PermissionError("Solo la administradora puede cambiar precios.")

    conexion.execute(
        "UPDATE productos SET precio = ? WHERE id = ?",
        (precio, producto_id),
    )


def agregar_al_carrito(producto: str, carrito: list[str] | None = None) -> list[str]:
    """Agrega un producto al carrito recibido o a uno nuevo."""
    if carrito is None:
        carrito = []
    carrito.append(producto)
    return carrito


def productos_por_pedir(conexion: sqlite3.Connection) -> list[str]:
    """Lista alfabéticamente productos cuyo inventario alcanzó el mínimo."""
    filas = conexion.execute(
        "SELECT nombre, existencias, minimo FROM productos"
    ).fetchall()
    resultado = [
        nombre for nombre, existencias, minimo in filas if existencias <= minimo
    ]
    return sorted(resultado)

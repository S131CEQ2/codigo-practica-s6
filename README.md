# Tienda La Esquina

Proyecto de práctica en Python para gestionar clientes, usuarios, precios de
productos e inventario con SQLite. La base de datos se crea al llamar a
`conectar`; por defecto es temporal y reside en memoria.

## Requisitos

- Python 3.10 o superior
- Dependencias de desarrollo fijadas en [`requirements-dev.txt`](requirements-dev.txt)

Instala las herramientas y ejecuta las pruebas y el linter desde esta carpeta:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check --select E,F,B,S .
python -m pip_audit -r requirements-dev.txt
```

La última comprobación requiere instalar `pip-audit` con
`python -m pip install pip-audit`.

## Uso básico

```python
from tienda import buscar_cliente, conectar

conexion = conectar()
conexion.execute(
    "INSERT INTO clientes (nombre, telefono, saldo_fiado) VALUES (?, ?, ?)",
    ("Ana", "3001112233", 12000),
)
print(buscar_cliente(conexion, "Ana"))
conexion.close()
```

El módulo incluye funciones para crear tablas, buscar clientes, guardar
contraseñas, cambiar precios, agregar productos al carrito y consultar
productos que deben pedirse. Las contraseñas se almacenan con scrypt y sal
aleatoria; las búsquedas usan parámetros SQL. `cambiar_precio` exige un usuario
cuyo rol sea `administradora`; la capa que invoque esta función debe construir
ese dato a partir de una sesión autenticada y confiable.

Este código es educativo, no una aplicación lista para producción: no incluye
autenticación de usuarios, interfaz, despliegue ni configuración de permisos
operativos. No se deben incluir credenciales reales en el código fuente.
El proyecto no tiene dependencias de ejecución externas; SQLite y el resto de
las funciones utilizadas pertenecen a la biblioteca estándar de Python.

## Archivos de apoyo

- [`revision_seguridad.md`](revision_seguridad.md): hallazgos, cambios y
  validaciones.
- [`bitacora_ia.md`](bitacora_ia.md): registro de las actividades de IA de esta
  semana.
- [`requirements-dev.txt`](requirements-dev.txt): herramientas de prueba y lint
  con versiones fijadas.
- [`LEEME.md`](LEEME.md): consigna original de la práctica.

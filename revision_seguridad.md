# Informe de revisión de código y seguridad

**Proyecto:** Tienda La Esquina

**Estudiante:** SANTIAGO CORTES JOVEN

**Fecha:** 2026-11-14
**Commit revisado:** no había historial Git en la copia recibida; la revisión se
hizo sobre los archivos originales entregados.
**Commits locales:** `dff088c` (código y entregables), `f951823` y `27afff6`
(actualizaciones del informe). No había commit anterior a la revisión.

## 1. Herramientas y criterios

- **Linter:** Ruff 0.17.5, con `ruff check --select E,F,B,S .`.
- **Pruebas:** pytest 9.2.0.
- **Auditoría de dependencias:** pip-audit 2.10.1 sobre
  `requirements-dev.txt`; no se encontraron vulnerabilidades conocidas.
- **Dependencias:** el programa solo usa la biblioteca estándar de Python. Las
  herramientas de desarrollo están fijadas en `requirements-dev.txt`.
- **Lista aplicada:** corrección y pruebas, diseño y legibilidad, seguridad,
  según `LEEME.md` y la plantilla de la semana 6.
- **Segunda revisión:** agente de IA de revisión de seguridad, solo lectura;
  sus tres hallazgos se verificaron contra el código y se probaron.

| Punto de seguridad | Aplica | Resultado |
|---|---|---|
| Inyección SQL | Sí | Corregida con consulta parametrizada y prueba de entrada manipulada. |
| Secretos en el código | Sí | Se retiró una constante de respaldo que la consigna identifica como ficticia; no se encontró una clave real. |
| Contraseñas | Sí | MD5 reemplazado por scrypt con sal aleatoria. |
| Control de acceso | Sí | Cambio de precio restringido al rol administradora y probado con usuario vendedor. |
| Dependencias | Sí | Sin dependencias externas de ejecución; dependencias de desarrollo fijadas y auditadas con pip-audit, sin vulnerabilidades conocidas. |

No se recibió un repositorio Git ni historial previo; por eso no se puede
afirmar si una clave estuvo en un historial remoto. No se generó un hash de
commit previo ficticio.

## 2. Hallazgos

Las líneas son las del código original.

| ID | Archivo y línea | Problema | Categoría | Severidad | Corrección |
|---|---|---|---|---|---|
| H-01 | `tienda.py:17` | El nombre del cliente se interpolaba en la consulta y permitía inyección SQL. | OWASP A03:2021 / CWE-89 | Alta | Parámetros SQL y prueba contra entrada manipulada. |
| H-02 | `tienda.py:26-27` | No se verificaba el rol al cambiar precios. | OWASP A01:2021 / CWE-862 | Alta | Se lanza `PermissionError` si el rol no es `administradora`; prueba de abuso añadida. |
| H-03 | `tienda.py:22` | Contraseñas con MD5 sin sal. | OWASP A02:2021 / CWE-328 | Media | `hashlib.scrypt` con sal aleatoria de 16 bytes. |
| Q-01 | `tienda.py:30` | Lista mutable como valor por defecto compartía carrito entre llamadas. | Ruff B006 | Media | Valor por defecto `None` y lista nueva. |
| Q-02 | `tienda.py:41` | Comparación redundante de una lista con `None`. | Ruff E711 | Baja | Se eliminó la comparación imposible. |
| Q-03 | `tienda.py`, `tests/test_tienda.py` | Importaciones y líneas fuera del estilo; importación no usada. | Ruff E401, E501, F401 | Baja | Importaciones y formato corregidos; `os` se usa para la sal criptográfica. |

La autorización presupone que el llamador entrega un rol obtenido de una
sesión autenticada y confiable. Este ejercicio no implementa autenticación;
un rol enviado directamente por el usuario final no es confiable.

**Avisos Ruff no corregidos:** ninguno. En particular, `S101` se ignora en
pruebas conforme a `pyproject.toml`, porque `assert` es normal en pytest.

## 3. Revisión con IA

**Prompt resumido (registrado en `bitacora_ia.md`):** revisar, sin editar,
inyección SQL, control de acceso, hash de contraseñas y otros riesgos
explotables del módulo y sus pruebas; entregar evidencia, líneas, severidad y
confianza.

| Hallazgo de IA | Verificación |
|---|---|
| Inyección SQL en búsqueda de clientes. | Real: se inspeccionó la consulta y se añadió una prueba de regresión. |
| Ausencia de control de rol para cambiar precios. | Real: se confirmó con el requisito de `LEEME.md` y se probó el rechazo de vendedor. |
| MD5 sin sal para contraseñas. | Real: se reemplazó y se verificó el formato de sal y huella. |

**Lo que la IA no encontró:** la revisión independiente se limitó a seguridad.
La ejecución de Ruff y la revisión manual detectaron además el carrito con
valor mutable por defecto y problemas de estilo/calidad.

## 4. Pendientes

| Pendiente | Motivo | Plan |
|---|---|---|
| Publicar el repositorio y compartir su enlace. | GitHub solicita iniciar sesión; esta computadora no tiene GitHub CLI ni remoto configurado. | Iniciar sesión en GitHub y subir el proyecto a `codigo-practica-s6`. |

**Claves expuestas:** Ninguna clave real identificada. La constante original se
marcaba expresamente como ficticia y fue retirada. No se pudo revisar historial
Git remoto porque no se recibió uno.

## Resultados de validación

- `python -m pytest -p no:cacheprovider -q`: 9 pruebas aprobadas.
- `python -m ruff check --select E,F,B,S .`: sin hallazgos.
- `python -m pip_audit -r requirements-dev.txt`: no se encontraron
  vulnerabilidades conocidas.
- Diagnósticos Pylance del workspace: ninguno.

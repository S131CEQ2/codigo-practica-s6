# Bitácora de IA — Semana 7

**Proyecto:** Tienda La Esquina — reglas de fiado y domicilio  
**Estudiante:** Santiago Cortés Joven  
**Fecha:** 22 de noviembre de 2026

## Entrada 1 — Diseño de casos con técnicas formales

**Prompt:** “A partir de las reglas de `LEEME.md`, diseña particiones de equivalencia y valores límite para `puede_fiar` y `costo_domicilio`. Para domicilio construye una tabla de decisión con compra desde $30.000 y distancia hasta 2 km. No deduzcas los esperados del código”.

**Resultado recibido:** casos para nuevo saldo por debajo, igual y por encima del cupo; valores inválidos no positivos; compra por debajo y desde $30.000; distancias dentro de 2 km, entre 2 y 5 km y superiores a 5 km.

**Verificación propia:** comparé los casos con la redacción de `LEEME.md`. Interpreté “no supera”, “hasta” y “desde” como condiciones inclusivas. Añadí los valores inmediatamente anteriores y posteriores a los límites para evitar que la prueba solo cubriera ejemplos comunes.

## Entrada 2 — Generación y revisión de pruebas

**Prompt:** “Genera pruebas con pytest usando `@pytest.mark.parametrize`, un comentario por fila y `pytest.raises` con el tipo exacto de excepción. Usa valores esperados fijos derivados de las reglas. No cambies el código de producción”.

**Resultado recibido:** pruebas iniciales para cupo, valores no positivos y domicilio. La propuesta inicial contenía una prueba débil (`is not None`), un `pytest.raises(Exception)` demasiado general y un esperado incorrecto para el caso de saldo exactamente igual al cupo.

**Verificación propia:** descarté la aserción débil, cambié la excepción al tipo exacto `ValueError` y corregí el esperado de igualdad a `True`, porque el nuevo saldo no supera el cupo cuando es igual. Incorporé pruebas para los límites de 2 km, $30.000 y 5 km.

## Entrada 3 — Datos sintéticos y revisión final

**Prompt:** “Propón datos sintéticos de prueba en pesos colombianos y kilómetros que cubran saldo cero, valores no positivos, límites exactos y valores inmediatamente antes y después de cada frontera. No uses información personal real”.

**Resultado recibido:** montos y distancias ficticios para parametrizar las pruebas.

**Verificación propia:** comprobé que no se incluyeran datos personales. Los valores se incorporaron directamente a los parámetros de pytest. Revisé que cada resultado esperado se justificara con la regla y no con el comportamiento previo del código.

## Registro de validación

Se debe ejecutar `python -m pytest -v` después de instalar `requirements-dev.txt`. Para comprobar la fuerza de las pruebas, se documentaron tres mutaciones independientes en `registro_pruebas.md`. Las mutaciones deben ejecutarse localmente, una por una, y sus salidas reales guardarse en `evidencias_mutaciones.txt`; esta bitácora no presenta como ejecutada una comprobación que no se haya realizado.

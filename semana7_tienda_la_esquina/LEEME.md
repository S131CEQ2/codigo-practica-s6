# Código de práctica, semana 7: la función con defecto oculto

Este módulo de Tienda La Esquina lo generó un asistente de IA. Tiene dos funciones y cada una tiene un defecto oculto. Tu trabajo es encontrar el de `puede_fiar` con pruebas bien diseñadas. `costo_domicilio` es un reto opcional.

**No uses este código en un proyecto real.**

## Las reglas de doña Marta

Las reglas son el oráculo: el resultado esperado de cada prueba sale de aquí, no de ejecutar el código.

**puede_fiar(saldo, cupo, valor)**

- Se puede fiar si el nuevo saldo (saldo + valor) no supera el cupo del cliente.
- El valor debe ser mayor que cero. Si no lo es, la función lanza `ValueError`.
- Devuelve `True` o `False`.

**costo_domicilio(compra, distancia_km)** (reto opcional)

- Gratis (0) si la distancia es hasta 2 km y la compra es desde $30.000.
- $3.000 si la distancia es hasta 5 km en los demás casos.
- Más de 5 km: no hay domicilio, la función devuelve `None`.
- Distancia negativa: `ValueError`.

## Qué hacer en la actividad (30 minutos, en parejas)

1. **Pide (5 min).** Pide a un asistente de IA pruebas con pytest para `puede_fiar` dándole solo el código de fiado.py, sin las reglas. Guárdalas en `tests/test_fiado.py`. Si no tienes acceso a un asistente, usa las pruebas de `tests/test_fiado_ia.py`, que generó una IA de esa misma forma.

2. **Ejecuta (5 min).** Instala pytest y ejecuta las pruebas. Anota cuántas pasan.

   ```
   pip install pytest
   pytest -v
   ```

3. **Diseña los límites (12 min).** Con la regla, no con el código, escribe la tabla de casos: particiones y valores límite. Conviértela en un `@pytest.mark.parametrize` con un comentario por fila. Ejecuta de nuevo.

4. **Registra (8 min).** Cuando encuentres el defecto, corrígelo en fiado.py y vuelve a ejecutar. Revisa cada prueba de la IA con las tres preguntas y anota en una tabla las que corregiste o descartaste y por qué.

## Las tres preguntas para cada prueba de la IA

1. ¿El esperado sale de la regla? Si no, corrígelo o descártala.
2. ¿Fallaría si rompo el código? Si no, es débil: fortalécela.
3. ¿Cubre algo que otra prueba no cubre? Si no, es redundante: descártala.

## Datos útiles

- Los montos son pesos enteros: el paso entre un valor límite y el siguiente es 1.
- `pytest.raises(ValueError)` comprueba el tipo de error; `pytest.raises(Exception)` acepta cualquiera.
- Para saber si tus pruebas protegen la función, cambia algo a propósito (por ejemplo `<=` por `<`), ejecuta y deshaz el cambio (con `git restore fiado.py` si trabajas en un repositorio, o desde una copia del archivo).

# Registro de pruebas — Semana 7

**Proyecto:** Tienda La Esquina — reglas de fiado y domicilio  
**Estudiante:** Santiago Cortés Joven  
**Fecha:** 22 de noviembre de 2026

## 1. Reglas y tablas de casos

### Función `validar_valor_fiado(valor)`

**Regla completa:** el valor que se desea fiar debe ser mayor que cero. Si es cero o negativo, la función lanza `ValueError`. Si es positivo, la validación termina sin error. Esta función separa la validación que ya estaba definida dentro de `puede_fiar` para que pueda probarse de forma independiente.

| Técnica | Partición o límite | Entrada | Esperado | Prueba |
|---|---|---:|---|---|
| Equivalencia válida | Entero positivo mínimo | 1 | No lanza error (`None`) | `test_validar_valor_fiado_acepta_positivos` |
| Equivalencia válida | Monto positivo | 10000 | No lanza error (`None`) | `test_validar_valor_fiado_acepta_positivos` |
| Límite inválido | Cero, frontera entre inválido y válido | 0 | `ValueError` | `test_validar_valor_fiado_rechaza_no_positivos` |
| Límite inválido | Primer entero debajo de cero | -1 | `ValueError` | `test_validar_valor_fiado_rechaza_no_positivos` |
| Equivalencia inválida | Monto negativo | -500 | `ValueError` | `test_validar_valor_fiado_rechaza_no_positivos` |

**Ambigüedades:** la regla original no especifica el tipo de dato admitido. Para esta suite se usan montos enteros en pesos, de acuerdo con el material del proyecto. La función devuelve `None` cuando la validación es correcta porque su responsabilidad es validar, no calcular.

### Función `puede_fiar(saldo, cupo, valor)`

**Regla completa:** se puede fiar si el nuevo saldo (`saldo + valor`) no supera el cupo del cliente. El valor debe ser mayor que cero; si no lo es, se lanza `ValueError`. La función devuelve `True` o `False`.

| Técnica | Partición o límite | Entrada (saldo, cupo, valor) | Esperado | Prueba |
|---|---|---|---|---|
| Equivalencia válida | Nuevo saldo menor que el cupo | (0, 50000, 10000) | `True` | `test_puede_fiar_particiones_y_limites` |
| Límite | Nuevo saldo exactamente igual al cupo | (40000, 50000, 10000) | `True` | `test_puede_fiar_particiones_y_limites` |
| Límite | Nuevo saldo un peso por encima | (40001, 50000, 10000) | `False` | `test_puede_fiar_particiones_y_limites` |
| Límite | Último peso permitido | (49999, 50000, 1) | `True` | `test_puede_fiar_particiones_y_limites` |
| Equivalencia inválida | Cupo ya agotado | (50000, 50000, 1) | `False` | `test_puede_fiar_particiones_y_limites` |
| Equivalencia inválida | Valor cero | (10000, 50000, 0) | `ValueError` | `test_puede_fiar_rechaza_valor_cero` |
| Equivalencia inválida | Valor negativo | (10000, 50000, -1) | `ValueError` | `test_puede_fiar_rechaza_valor_negativo` |

**Ambigüedades:** no se define en el enunciado qué hacer con saldos o cupos negativos ni con decimales. Los casos usan montos enteros no negativos y comparan el nuevo saldo con el cupo tal como está escrito en la regla.

### Función `costo_domicilio(compra, distancia_km)`

**Regla completa:** el domicilio es gratis (`0`) si la distancia es hasta 2 km y la compra es desde $30.000. Si la distancia es hasta 5 km en los demás casos, cuesta $3.000. Si supera 5 km, no hay domicilio y devuelve `None`. Una distancia negativa lanza `ValueError`.

**Tabla de decisión para la gratuidad (dentro de la zona de cobertura de hasta 5 km):**

| Compra >= $30.000 | Distancia <= 2 km | Resultado |
|---|---|---:|
| Sí | Sí | $0 |
| Sí | No | $3.000 |
| No | Sí | $3.000 |
| No | No | $3.000 |

La condición de distancia mayor a 5 km se evalúa aparte porque anula la disponibilidad, sin importar el valor de compra.

| Técnica | Partición o límite | Entrada (compra, distancia) | Esperado | Prueba |
|---|---|---|---:|---|
| Límite | Compra justo en mínimo y distancia justo en máximo gratis | (30000, 2) | 0 | `test_costo_domicilio_tabla_decision_y_limites` |
| Límite | Distancia apenas superior a 2 km | (30000, 2.01) | 3000 | `test_costo_domicilio_tabla_decision_y_limites` |
| Límite | Compra un peso debajo del mínimo | (29999, 2) | 3000 | `test_costo_domicilio_tabla_decision_y_limites` |
| Decisión | No se cumple ninguna condición de gratuidad | (29999, 2.01) | 3000 | `test_costo_domicilio_tabla_decision_y_limites` |
| Límite | Distancia exactamente 5 km | (50000, 5) | 3000 | `test_costo_domicilio_tabla_decision_y_limites` |
| Límite | Distancia apenas superior a 5 km | (50000, 5.01) | `None` | `test_costo_domicilio_tabla_decision_y_limites` |
| Equivalencia | Compra baja a distancia cero | (0, 0) | 3000 | `test_costo_domicilio_tabla_decision_y_limites` |
| Equivalencia inválida | Distancia negativa | (50000, -0.01) | `ValueError` | `test_costo_domicilio_rechaza_distancia_negativa` |

**Ambigüedades:** se interpreta “hasta” como inclusivo (`<=`) y “desde $30.000” como inclusivo (`>=`). Se admiten distancias decimales para comprobar el primer valor por encima de cada frontera.

## 2. Revisión de pruebas generadas por IA

**Prompt de revisión:** “Revisa las pruebas de `tests/test_fiado_ia.py` usando exclusivamente las reglas de LEEME.md. Señala esperados incorrectos, aserciones débiles, tipos de excepción demasiado generales y casos redundantes. No modifiques el código de producción”.

| Prueba inicial | Decisión | Razón | Qué se hizo |
|---|---|---|---|
| `test_fiar_cliente_sin_deuda` | Conservada | El esperado `True` se deriva de que el nuevo saldo no supera el cupo | Se mantuvo como caso parametrizado de saldo bajo |
| `test_no_fiar_si_supera_cupo` | Conservada | Comprueba un nuevo saldo superior al cupo | Se mantuvo como caso parametrizado |
| `test_fiar_justo_en_cupo` | Corregida | La IA esperaba `False`, pero la regla dice “no supera”; igualdad sí está permitida | Se cambió el esperado a `True` y se añadió el caso límite |
| `test_fiar_devuelve_algo` | Descartada | `is not None` acepta tanto `True` como `False` y no verifica la regla | Se reemplazó por comparación exacta con `is True` |
| `test_fiar_varios_saldos` | Corregida | Casos similares y poco informativos no cubrían el borde del cupo | Se reemplazaron por particiones y valores inmediatamente alrededor del límite |
| `test_valor_cero_lanza_error` | Corregida | No verificaba el mensaje, aunque el tipo era correcto | Se conservó verificando `ValueError` y su mensaje |
| `test_valor_negativo` | Corregida | `pytest.raises(Exception)` acepta errores de cualquier tipo | Se cambió a `pytest.raises(ValueError)` |
| Pruebas de domicilio con distancia 1 km y 4 km | Conservadas y ampliadas | Cubren casos comunes, pero no las fronteras inclusivas | Se añadieron 2, 2.01, 5 y 5.01 km, además de la matriz de decisión |

**Resultado de la revisión:** las pruebas generadas no se aceptaron automáticamente. Se corrigieron los esperados y las aserciones débiles con base en las reglas escritas en `LEEME.md`.

## 3. Romper el código a propósito

Los cambios se hicieron de uno en uno sobre una copia temporal del archivo. Después de cada ejecución se restauró el archivo original corregido. Los resultados se deben respaldar con la salida de consola guardada en `evidencias_mutaciones.txt`.

| Mutación temporal | Función | Prueba que debe detectarla | Resultado esperado de la mutación | Restauración |
|---|---|---|---|---|
| Cambiar `saldo + valor <= cupo` por `saldo + valor < cupo` | `puede_fiar` | `test_puede_fiar_particiones_y_limites` con (40000, 50000, 10000) | Falla porque igualdad debe devolver `True` | Se restaura `fiado.py` |
| Cambiar `distancia_km <= 2` por `distancia_km < 2` | `costo_domicilio` | `test_costo_domicilio_tabla_decision_y_limites` con (30000, 2) | Falla porque 2 km todavía es gratis | Se restaura `fiado.py` |
| Cambiar `compra >= 30000` por `compra > 30000` | `costo_domicilio` | `test_costo_domicilio_tabla_decision_y_limites` con (30000, 2) | Falla porque $30.000 alcanza el mínimo | Se restaura `fiado.py` |

**Nota de evidencia:** ejecutar las tres mutaciones localmente y conservar las salidas en `evidencias_mutaciones.txt`. No se debe afirmar que se ejecutaron si no se realizó esa comprobación en el equipo.

## 4. Datos de prueba sintéticos

**Origen:** valores inventados para pruebas unitarias, construidos manualmente con apoyo de IA a partir de los límites definidos en las reglas. No se utilizaron nombres, teléfonos ni datos de personas reales.

**Datos difíciles incluidos:** saldo cero; valor cero y negativo; valores monetarios inmediatamente antes, exactamente en y después del cupo; compra de $29.999 y $30.000; distancias negativas, 0, 2, 2.01, 5 y 5.01 km. Se usan valores locales de pesos colombianos y kilómetros.

Los casos se suministran directamente mediante `pytest.mark.parametrize`, por lo que no se requiere fixture de clientes reales ni una base de datos.

## 5. Comandos de verificación

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Los resultados de ejecución quedan registrados en `evidencias_pytest.txt`. Las pruebas de mutación se documentan separadamente en `evidencias_mutaciones.txt`.

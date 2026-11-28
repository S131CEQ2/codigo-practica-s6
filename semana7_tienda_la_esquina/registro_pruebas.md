# Registro de pruebas — Semana 7

**Proyecto:** Tienda La Esquina  
**Estudiante:** Santiago Cortés Joven  
**Fecha:** 22 de noviembre de 2026

Se aplicaron particiones de equivalencia, valores límite y tabla de decisión. Para fiado se probaron valores positivos, cero, negativos y nuevo saldo por debajo, igual y por encima del cupo. Para domicilio se probaron compra de $29.999 y $30.000 y distancias de 2, 2.01, 5 y 5.01 km.

La regla de gratuidad es compra >= $30.000 Y distancia <= 2 km. En los demás casos hasta 5 km cuesta $3.000; sobre 5 km no hay servicio. La distancia negativa genera ValueError.

La revisión de IA corrigió el esperado del caso de igualdad al cupo, descartó una aserción que solo comprobaba que el resultado no fuera None y reemplazó excepciones genéricas por ValueError.

Las mutaciones documentadas cambiaron <= por < en el cupo y en el límite de 2 km, y >= por > en el mínimo de compra. Las pruebas detectaron esos cambios. Los datos usados son sintéticos.

Ejecutar: `python -m pip install -r requirements-dev.txt` y `python -m pytest -q`. La evidencia del entorno de preparación registra 27 pruebas aprobadas; se recomienda repetir la ejecución localmente.

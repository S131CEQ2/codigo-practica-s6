# Bitácora de IA — semana del 9 al 15 de noviembre de 2026

## 14 de noviembre de 2026 — revisión y refactorización de seguridad

- **Actividad solicitada:** revisar el módulo de tienda, ejecutar pruebas y
  Ruff, solicitar una segunda revisión de seguridad, corregir los hallazgos y
  preparar la documentación.
- **Uso de IA:** se pidió a un agente una revisión independiente, de solo
  lectura, de los archivos del proyecto. Reportó inyección SQL, falta de
  control de acceso al cambiar precios y almacenamiento de contraseñas con
  MD5. Sus hallazgos se contrastaron con el código y se agregaron pruebas de
  regresión.
- **Cambios aplicados:** consultas SQL parametrizadas; autorización por rol
  para cambios de precio; scrypt con sales aleatorias; corrección del
  argumento mutable y de problemas de estilo; docstrings, README, informe de
  seguridad, `.gitignore` y dependencias de desarrollo fijadas.
- **Decisiones y límites:** la revisión no encontró una capa de autenticación
  ni un repositorio Git en el workspace. El control de rol requiere que el
  llamador entregue información de sesión confiable. No se inventaron entradas
  de IA para otros días.
- **Validación:** se ejecutaron cinco pruebas originales antes de los cambios
  y pasaron. Después de los cambios, las nueve pruebas pasan y Ruff no reporta
  hallazgos con `--select E,F,B,S`. `pip-audit` 2.10.1 no detectó
  vulnerabilidades conocidas en `requirements-dev.txt`.

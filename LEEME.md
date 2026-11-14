# Código de práctica, semana 6: revisión de seguridad

Este módulo de Tienda La Esquina lo generó un asistente de IA. Funciona y sus 5 pruebas pasan. Pero tiene problemas de calidad y de seguridad sembrados a propósito.

**No uses este código en un proyecto real.** La clave que aparece es ficticia.

## Qué hacer en la actividad (20 minutos, en parejas)

1. Instala las herramientas y ejecuta las pruebas:

   ```
   pip install pytest ruff
   pytest
   ```

2. Pasa el linter con reglas de estilo, errores, errores probables y seguridad:

   ```
   ruff check --select E,F,B,S .
   ```

3. Aplica la lista de revisión de la semana. Busca lo que el linter no encuentra: piensa en las reglas del negocio de la tienda. Pista: solo la administradora puede cambiar precios.

4. Corrige los problemas. Las 5 pruebas originales deben seguir pasando. Agrega al menos una prueba de abuso.

5. Documenta cada hallazgo en una tabla: línea, problema, categoría OWASP o tipo, severidad y corrección.

## Datos útiles

- Hay 4 vulnerabilidades de seguridad y al menos 4 problemas de calidad.
- La librería estándar de Python tiene `hashlib.scrypt` y `os.environ`.
- Para el control de acceso, el usuario llega como un diccionario con las claves `usuario` y `rol`.

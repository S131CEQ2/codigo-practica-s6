# Reglas funcionales

## puede_fiar(saldo, cupo, valor)
Se puede fiar si saldo + valor no supera el cupo. El valor debe ser mayor que cero; si no, ValueError. Devuelve True o False.

## costo_domicilio(compra, distancia_km)
Gratis si distancia <= 2 km y compra >= $30.000. Cuesta $3.000 hasta 5 km en los demás casos. Sobre 5 km devuelve None. Distancia negativa genera ValueError.

"""Reglas de fiado y domicilio de Tienda La Esquina."""


def validar_valor_fiado(valor):
    if valor <= 0:
        raise ValueError("El valor debe ser positivo")


def puede_fiar(saldo, cupo, valor):
    validar_valor_fiado(valor)
    return saldo + valor <= cupo


def costo_domicilio(compra, distancia_km):
    if distancia_km < 0:
        raise ValueError("La distancia no puede ser negativa")
    if distancia_km > 5:
        return None
    if distancia_km <= 2 and compra >= 30000:
        return 0
    return 3000

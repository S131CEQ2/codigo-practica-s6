"""Reglas de fiado y domicilio de Tienda La Esquina.

Las reglas funcionales están descritas en LEEME.md y registro_pruebas.md.
"""


def validar_valor_fiado(valor):
    """Valida que el valor que se desea fiar sea estrictamente positivo.

    Lanza ValueError cuando valor es cero o negativo. Si es válido,
    devuelve None.
    """
    if valor <= 0:
        raise ValueError("El valor debe ser positivo")


def puede_fiar(saldo, cupo, valor):
    """Indica si el nuevo saldo no supera el cupo del cliente.

    El valor debe ser positivo; de lo contrario se lanza ValueError.
    """
    validar_valor_fiado(valor)
    return saldo + valor <= cupo


def costo_domicilio(compra, distancia_km):
    """Calcula el costo del domicilio según compra y distancia.

    Gratis si distancia <= 2 km y compra >= 30000; cuesta 3000 pesos
    si distancia <= 5 km en los demás casos; sobre 5 km devuelve None.
    Una distancia negativa genera ValueError.
    """
    if distancia_km < 0:
        raise ValueError("La distancia no puede ser negativa")
    if distancia_km > 5:
        return None
    if distancia_km <= 2 and compra >= 30000:
        return 0
    return 3000

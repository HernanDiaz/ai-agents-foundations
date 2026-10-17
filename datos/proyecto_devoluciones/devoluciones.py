"""Cálculo de devoluciones de Ciclos Norte.

Reglas de la tienda:
- Solo se pueden devolver pedidos entregados, en los 30 días siguientes a la entrega
  (el día 30 todavía se puede).
- Se reembolsa el importe del pedido. Si el motivo es «defectuoso», se reembolsan también
  los gastos de envío (4,95 euros en la península y 9,95 en las islas).
- Los importes se redondean a dos decimales.
"""
from datetime import date

PLAZO_DIAS = 30
GASTOS_ENVIO = {"peninsula": 4.95, "islas": 9.95}
ISLAS = ("Baleares", "Canarias", "Tenerife", "Mallorca", "Ibiza", "Menorca",
         "Gran Canaria", "Lanzarote", "Santa Cruz de Tenerife")


def dias_desde_entrega(fecha_entrega, hoy):
    """Días que han pasado desde la entrega. Las fechas son textos AAAA-MM-DD."""
    return (date.fromisoformat(hoy) - date.fromisoformat(fecha_entrega)).days


def se_puede_devolver(pedido, hoy):
    """True si el pedido está entregado y dentro del plazo de devolución."""
    if pedido["estado"] != "entregado":
        return False
    return dias_desde_entrega(pedido["fecha_entrega"], hoy) <= PLAZO_DIAS


def zona(destino):
    """«islas» si el destino es una isla; «peninsula» en otro caso."""
    return "islas" if any(isla.lower() in destino.lower() for isla in ISLAS) else "peninsula"


def importe_reembolso(pedido, motivo):
    """Importe que se devuelve al cliente, redondeado a dos decimales."""
    importe = pedido["importe"]
    if motivo.lower() == "defectuoso":
        importe += GASTOS_ENVIO[zona(pedido["destino"])]
    return round(importe, 2)


def resumen_devolucion(numero, pedido, motivo, hoy):
    """Texto para el cliente con el resultado de la devolución."""
    if not se_puede_devolver(pedido, hoy):
        return f"El pedido {numero} no se puede devolver."
    return (f"Devolución del pedido {numero} aceptada: se reembolsarán "
            f"{importe_reembolso(pedido, motivo):.2f} euros.")

"""Pruebas del cálculo de devoluciones. Se ejecutan con: python -m unittest -v"""
import unittest

from devoluciones import (dias_desde_entrega, importe_reembolso, resumen_devolucion,
                          se_puede_devolver, zona)

HOY = "2026-10-13"
LAURA = {"estado": "entregado", "fecha_entrega": "2026-09-17", "importe": 589,
         "destino": "Valladolid"}
RAUL = {"estado": "entregado", "fecha_entrega": "2026-09-04", "importe": 99, "destino": "León"}
ELENA = {"estado": "entregado", "fecha_entrega": "2026-09-30", "importe": 35.5,
         "destino": "Santa Cruz de Tenerife"}
LUCIA = {"estado": "enviado", "importe": 74, "destino": "Gijón"}


class PruebasDevoluciones(unittest.TestCase):

    def test_dias(self):
        self.assertEqual(dias_desde_entrega("2026-09-17", HOY), 26)
        self.assertEqual(dias_desde_entrega("2026-08-31", "2026-09-02"), 2)

    def test_plazo(self):
        self.assertTrue(se_puede_devolver(LAURA, HOY))
        self.assertFalse(se_puede_devolver(RAUL, HOY))

    def test_ultimo_dia(self):
        self.assertTrue(se_puede_devolver(LAURA, "2026-10-17"))
        self.assertFalse(se_puede_devolver(LAURA, "2026-10-18"))

    def test_no_entregado(self):
        self.assertFalse(se_puede_devolver(LUCIA, HOY))

    def test_zona(self):
        self.assertEqual(zona("Santa Cruz de Tenerife"), "islas")
        self.assertEqual(zona("Palma de Mallorca"), "islas")
        self.assertEqual(zona("Valladolid"), "peninsula")

    def test_reembolso(self):
        self.assertEqual(importe_reembolso(LAURA, "talla"), 589)
        self.assertEqual(importe_reembolso(LAURA, "Defectuoso"), 593.95)
        self.assertEqual(importe_reembolso(ELENA, "defectuoso"), 45.45)

    def test_resumen(self):
        self.assertEqual(resumen_devolucion("CN-10482", LAURA, "talla", HOY),
                         "Devolución del pedido CN-10482 aceptada: se reembolsarán 589.00 euros.")
        self.assertEqual(resumen_devolucion("CN-10544", RAUL, "talla", HOY),
                         "El pedido CN-10544 no se puede devolver.")


if __name__ == "__main__":
    unittest.main()

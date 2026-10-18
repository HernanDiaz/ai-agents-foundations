"""Tests of the return calculations. Run them with: python -m unittest -v"""
import unittest

from returns import (can_return, days_since_delivery, refund_amount, return_summary,
                     zone)

TODAY = "2026-10-13"
LAURA = {"status": "delivered", "delivery_date": "2026-09-17", "amount": 589,
         "destination": "Seattle"}
RALPH = {"status": "delivered", "delivery_date": "2026-09-04", "amount": 99,
         "destination": "Boise"}
ELLEN = {"status": "delivered", "delivery_date": "2026-09-30", "amount": 35.5,
         "destination": "Honolulu"}
LUCY = {"status": "shipped", "amount": 74, "destination": "Eugene"}


class ReturnTests(unittest.TestCase):

    def test_days(self):
        self.assertEqual(days_since_delivery("2026-09-17", TODAY), 26)
        self.assertEqual(days_since_delivery("2026-08-31", "2026-09-02"), 2)

    def test_deadline(self):
        self.assertTrue(can_return(LAURA, TODAY))
        self.assertFalse(can_return(RALPH, TODAY))

    def test_last_day(self):
        self.assertTrue(can_return(LAURA, "2026-10-17"))
        self.assertFalse(can_return(LAURA, "2026-10-18"))

    def test_not_delivered(self):
        self.assertFalse(can_return(LUCY, TODAY))

    def test_zone(self):
        self.assertEqual(zone("Honolulu"), "alaska_hawaii")
        self.assertEqual(zone("Anchorage, Alaska"), "alaska_hawaii")
        self.assertEqual(zone("Seattle"), "contiguous")

    def test_refund(self):
        self.assertEqual(refund_amount(LAURA, "wrong size"), 589)
        self.assertEqual(refund_amount(LAURA, "Defective"), 593.95)
        self.assertEqual(refund_amount(ELLEN, "defective"), 45.45)

    def test_summary(self):
        self.assertEqual(return_summary("NC-10482", LAURA, "wrong size", TODAY),
                         "Return of order NC-10482 accepted: $589.00 will be refunded.")
        self.assertEqual(return_summary("NC-10544", RALPH, "wrong size", TODAY),
                         "Order NC-10544 cannot be returned.")


if __name__ == "__main__":
    unittest.main()

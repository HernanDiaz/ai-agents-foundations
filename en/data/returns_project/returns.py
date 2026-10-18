"""Return calculations of North Cycles.

Store rules:
- Only delivered orders can be returned, within the 30 days after delivery
  (day 30 is still allowed).
- The order amount is refunded. If the reason is "defective", the shipping cost is
  refunded too ($4.95 in the contiguous US and $9.95 in Alaska and Hawaii).
- Amounts are rounded to two decimals.
"""
from datetime import date

RETURN_DAYS = 30
SHIPPING_COSTS = {"contiguous": 4.95, "alaska_hawaii": 9.95}
ALASKA_HAWAII = ("Alaska", "Hawaii", "Anchorage", "Fairbanks", "Juneau",
                 "Honolulu", "Maui", "Oahu", "Hilo")


def days_since_delivery(delivery_date, today):
    """Days that have passed since delivery. Dates are YYYY-MM-DD strings."""
    return (date.fromisoformat(today) - date.fromisoformat(delivery_date)).days


def can_return(order, today):
    """True if the order is delivered and within the return period."""
    if order["status"] != "delivered":
        return False
    return days_since_delivery(order["delivery_date"], today) <= RETURN_DAYS


def zone(destination):
    """The zone: "alaska_hawaii" for Alaska and Hawaii; "contiguous" otherwise."""
    return ("alaska_hawaii"
            if any(place.lower() in destination.lower() for place in ALASKA_HAWAII)
            else "contiguous")


def refund_amount(order, reason):
    """Amount refunded to the customer, rounded to two decimals."""
    amount = order["amount"]
    if reason.lower() == "defective":
        amount += SHIPPING_COSTS[zone(order["destination"])]
    return round(amount, 2)


def return_summary(number, order, reason, today):
    """Text for the customer with the result of the return."""
    if not can_return(order, today):
        return f"Order {number} cannot be returned."
    return (f"Return of order {number} accepted: "
            f"${refund_amount(order, reason):.2f} will be refunded.")

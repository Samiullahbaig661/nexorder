"""
core/patterns/decorator.py
==========================
Decorator Pattern — wraps an OrderComponent to add dynamic costs.

Pattern role:  Structural
Problem solved: Add responsibilities (insurance, express, gift wrap)
                to an order *at runtime* without subclassing explosion.
"""

from core.interfaces import OrderComponent


# ─── Concrete Component (Base Order) ──────────────────────────────────────────

class BaseOrder(OrderComponent):
    """Leaf component — the plain order before any add-ons."""

    def __init__(self, product_name: str, base_price: float) -> None:
        self._product = product_name
        self._base_price = base_price

    def get_description(self) -> str:
        return f"{self._product}"

    def get_cost(self) -> float:
        return self._base_price


# ─── Abstract Decorator ────────────────────────────────────────────────────────

class OrderDecorator(OrderComponent):
    """
    Abstract wrapper that holds a reference to any OrderComponent.
    Concrete decorators extend this and call super() methods.
    """

    def __init__(self, order: OrderComponent) -> None:
        self._wrapped = order

    def get_description(self) -> str:
        return self._wrapped.get_description()

    def get_cost(self) -> float:
        return self._wrapped.get_cost()


# ─── Concrete Decorators ───────────────────────────────────────────────────────

class ExpressDeliveryDecorator(OrderDecorator):
    """
    Adds express shipping surcharge (+$15.00).
    Guarantees 24-hour delivery window.
    """

    SURCHARGE: float = 15.00
    LABEL: str = "Express Delivery"

    def get_description(self) -> str:
        return f"{self._wrapped.get_description()} + {self.LABEL}"

    def get_cost(self) -> float:
        return self._wrapped.get_cost() + self.SURCHARGE


class InsuranceDecorator(OrderDecorator):
    """
    Wraps order with shipment insurance (2 % of current total, min $3).
    """

    RATE: float = 0.02
    MIN_FEE: float = 3.00
    LABEL: str = "Shipment Insurance"

    def get_description(self) -> str:
        return f"{self._wrapped.get_description()} + {self.LABEL}"

    def get_cost(self) -> float:
        base = self._wrapped.get_cost()
        fee = max(base * self.RATE, self.MIN_FEE)
        return base + fee


class GiftWrapDecorator(OrderDecorator):
    """
    Adds premium gift wrapping service (+$5.00).
    Includes a personalised card slot.
    """

    SURCHARGE: float = 5.00
    LABEL: str = "Gift Wrap"

    def get_description(self) -> str:
        return f"{self._wrapped.get_description()} + {self.LABEL}"

    def get_cost(self) -> float:
        return self._wrapped.get_cost() + self.SURCHARGE


class CarbonNeutralDecorator(OrderDecorator):
    """
    Offsets carbon footprint of delivery (+$2.00 carbon credit).
    """

    SURCHARGE: float = 2.00
    LABEL: str = "Carbon Neutral Shipping"

    def get_description(self) -> str:
        return f"{self._wrapped.get_description()} + {self.LABEL}"

    def get_cost(self) -> float:
        return self._wrapped.get_cost() + self.SURCHARGE


# ─── Decorator Registry (name → class) ────────────────────────────────────────

DECORATOR_REGISTRY: dict[str, type[OrderDecorator]] = {
    "express":      ExpressDeliveryDecorator,
    "insurance":    InsuranceDecorator,
    "gift_wrap":    GiftWrapDecorator,
    "carbon":       CarbonNeutralDecorator,
}

DECORATOR_LABELS: dict[str, str] = {
    "express":   f"Express Delivery (+${ExpressDeliveryDecorator.SURCHARGE:.2f})",
    "insurance": f"Shipment Insurance (+2%, min ${InsuranceDecorator.MIN_FEE:.2f})",
    "gift_wrap": f"Gift Wrap (+${GiftWrapDecorator.SURCHARGE:.2f})",
    "carbon":    f"Carbon Neutral (+${CarbonNeutralDecorator.SURCHARGE:.2f})",
}


def build_order(product_name: str, base_price: float, add_ons: list[str]) -> OrderComponent:
    """
    Convenience builder — chains decorators onto a BaseOrder.

    Args:
        product_name: Display name of the product.
        base_price:   Original product price.
        add_ons:      Keys from DECORATOR_REGISTRY to apply in order.

    Returns:
        Fully decorated OrderComponent ready for cost calculation.
    """
    order: OrderComponent = BaseOrder(product_name, base_price)
    for key in add_ons:
        decorator_cls = DECORATOR_REGISTRY.get(key)
        if decorator_cls:
            order = decorator_cls(order)
    return order

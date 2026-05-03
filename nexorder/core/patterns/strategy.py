"""
core/patterns/strategy.py
=========================
Strategy Pattern — interchangeable discount algorithms at checkout.

Pattern role:  Behavioral
Problem solved: Select and swap discount logic at runtime without
                modifying the checkout pipeline (Open/Closed Principle).
"""

from core.interfaces import DiscountStrategy


# ─── Concrete Strategies ───────────────────────────────────────────────────────

class NoDiscount(DiscountStrategy):
    """Null-object strategy — passes total through unchanged."""

    def apply_discount(self, total: float) -> float:
        return total

    def get_label(self) -> str:
        return "No Discount"


class PercentageDiscount(DiscountStrategy):
    """Applies a fixed percentage reduction (e.g., 10 % off)."""

    def __init__(self, percent: float) -> None:
        if not 0 < percent < 100:
            raise ValueError("Percent must be between 0 and 100.")
        self._percent = percent

    def apply_discount(self, total: float) -> float:
        return round(total * (1 - self._percent / 100), 2)

    def get_label(self) -> str:
        return f"{self._percent:.0f}% Off"


class FlatDiscount(DiscountStrategy):
    """Subtracts a fixed dollar amount; floor is $0."""

    def __init__(self, amount: float) -> None:
        self._amount = amount

    def apply_discount(self, total: float) -> float:
        return round(max(total - self._amount, 0.0), 2)

    def get_label(self) -> str:
        return f"${self._amount:.2f} Flat Off"


class BlackFridayDiscount(DiscountStrategy):
    """30 % discount — typical Black Friday blitz."""

    RATE: float = 30.0

    def apply_discount(self, total: float) -> float:
        return round(total * (1 - self.RATE / 100), 2)

    def get_label(self) -> str:
        return "🖤 Black Friday (30% Off)"


class FirstOrderDiscount(DiscountStrategy):
    """15 % welcome discount for first-time customers."""

    RATE: float = 15.0

    def apply_discount(self, total: float) -> float:
        return round(total * (1 - self.RATE / 100), 2)

    def get_label(self) -> str:
        return "🎉 First Order (15% Off)"


class SeasonalSaleDiscount(DiscountStrategy):
    """Tiered seasonal discount: 5 % < $100, 10 % $100-$300, 20 % > $300."""

    def apply_discount(self, total: float) -> float:
        if total < 100:
            rate = 0.05
        elif total <= 300:
            rate = 0.10
        else:
            rate = 0.20
        return round(total * (1 - rate), 2)

    def get_label(self) -> str:
        return "🌸 Seasonal Sale (5–20% Tiered)"


# ─── Strategy Registry ─────────────────────────────────────────────────────────

STRATEGY_REGISTRY: dict[str, DiscountStrategy] = {
    "none":       NoDiscount(),
    "black_friday": BlackFridayDiscount(),
    "first_order":  FirstOrderDiscount(),
    "seasonal":     SeasonalSaleDiscount(),
    "percent_10":   PercentageDiscount(10),
    "flat_20":      FlatDiscount(20),
}


def get_strategy(key: str) -> DiscountStrategy:
    """
    Return the named DiscountStrategy; falls back to NoDiscount.

    Args:
        key: Key from STRATEGY_REGISTRY.

    Returns:
        Matching DiscountStrategy instance.
    """
    return STRATEGY_REGISTRY.get(key, NoDiscount())

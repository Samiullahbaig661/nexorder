"""
core/interfaces.py
==================
Abstract Base Classes (ABCs) defining contracts for all design patterns.
Follows Interface Segregation Principle (ISP) from SOLID.
"""

from abc import ABC, abstractmethod
from typing import Any


# ─── Factory Method Interface ──────────────────────────────────────────────────

class UserInterface(ABC):
    """Abstract contract for all user types created by AccountFactory."""

    @abstractmethod
    def get_dashboard_data(self) -> dict:
        """Return role-specific dashboard payload."""
        ...

    @abstractmethod
    def get_permissions(self) -> list[str]:
        """Return list of allowed actions for this role."""
        ...


# ─── Decorator Pattern Interface ───────────────────────────────────────────────

class OrderComponent(ABC):
    """Base component contract for the Order Decorator chain."""

    @abstractmethod
    def get_description(self) -> str:
        """Return human-readable order description."""
        ...

    @abstractmethod
    def get_cost(self) -> float:
        """Return total computed cost of the order."""
        ...


# ─── Strategy Pattern Interface ────────────────────────────────────────────────

class DiscountStrategy(ABC):
    """Strategy interface for interchangeable discount algorithms."""

    @abstractmethod
    def apply_discount(self, total: float) -> float:
        """Compute and return final price after discount."""
        ...

    @abstractmethod
    def get_label(self) -> str:
        """Return display name for this strategy."""
        ...


# ─── Observer Pattern Interfaces ───────────────────────────────────────────────

class Observer(ABC):
    """Subscriber contract — receives updates from a Subject."""

    @abstractmethod
    def update(self, event: str, payload: dict) -> str:
        """React to a subject notification; return a log message."""
        ...


class Subject(ABC):
    """Publisher contract — manages observers and fires notifications."""

    @abstractmethod
    def attach(self, observer: Observer) -> None:
        ...

    @abstractmethod
    def detach(self, observer: Observer) -> None:
        ...

    @abstractmethod
    def notify(self, event: str, payload: dict) -> list[str]:
        """Broadcast event to all attached observers; return log list."""
        ...

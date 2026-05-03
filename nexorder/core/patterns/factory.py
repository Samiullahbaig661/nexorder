"""
core/patterns/factory.py
========================
Factory Method Pattern — AccountFactory creates typed User objects.

Pattern role:  Creational
Problem solved: Decouple object creation from business logic; callers
                ask for a User by role-string, not by concrete class.
"""

from core.interfaces import UserInterface


# ─── Concrete Products ─────────────────────────────────────────────────────────

class CustomerUser(UserInterface):
    """Concrete user: regular shopper."""

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email
        self.role = "customer"

    def get_dashboard_data(self) -> dict:
        return {
            "role": self.role,
            "name": self.name,
            "email": self.email,
            "widgets": ["My Orders", "Wishlist", "Track Package", "Reviews"],
            "theme": "blue",
            "icon": "🛒",
        }

    def get_permissions(self) -> list[str]:
        return ["browse_products", "place_order", "track_order", "write_review"]


class VendorUser(UserInterface):
    """Concrete user: product seller."""

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email
        self.role = "vendor"

    def get_dashboard_data(self) -> dict:
        return {
            "role": self.role,
            "name": self.name,
            "email": self.email,
            "widgets": ["Product Listings", "Sales Analytics", "Inventory", "Payouts"],
            "theme": "green",
            "icon": "🏪",
        }

    def get_permissions(self) -> list[str]:
        return ["list_products", "manage_inventory", "view_analytics", "request_payout"]


class AdminUser(UserInterface):
    """Concrete user: platform administrator."""

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email
        self.role = "admin"

    def get_dashboard_data(self) -> dict:
        return {
            "role": self.role,
            "name": self.name,
            "email": self.email,
            "widgets": ["User Management", "Order Overview", "System Logs", "Revenue Reports"],
            "theme": "purple",
            "icon": "⚙️",
        }

    def get_permissions(self) -> list[str]:
        return ["manage_users", "manage_vendors", "view_all_orders", "configure_system", "view_logs"]


# ─── Factory (Creator) ─────────────────────────────────────────────────────────

class AccountFactory:
    """
    Factory Method: instantiates the correct UserInterface subclass
    based on a role string.  Client code never imports concrete classes.
    """

    _registry: dict[str, type[UserInterface]] = {
        "customer": CustomerUser,
        "vendor":   VendorUser,
        "admin":    AdminUser,
    }

    @classmethod
    def create_user(cls, user_type: str, name: str, email: str) -> UserInterface:
        """
        Factory method — returns a fully constructed User object.

        Args:
            user_type: One of 'customer', 'vendor', 'admin'.
            name:      Display name.
            email:     Contact email.

        Returns:
            Concrete UserInterface instance.

        Raises:
            ValueError: If user_type is not registered.
        """
        klass = cls._registry.get(user_type.lower())
        if klass is None:
            raise ValueError(
                f"Unknown user type '{user_type}'. "
                f"Valid types: {list(cls._registry)}"
            )
        return klass(name=name, email=email)

    @classmethod
    def available_types(cls) -> list[str]:
        """Return all registered user-type keys."""
        return list(cls._registry.keys())

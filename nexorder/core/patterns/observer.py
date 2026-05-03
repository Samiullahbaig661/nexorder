"""
core/patterns/observer.py
=========================
Observer Pattern — event-driven notifications on order status changes.

Pattern role:  Behavioral
Problem solved: Decouple the order lifecycle from notification side-effects.
                New observers (Push, Webhook) can be added without touching
                the order pipeline (Open/Closed Principle).
"""

from core.interfaces import Observer, Subject


# ─── Concrete Observers ────────────────────────────────────────────────────────

class EmailNotificationObserver(Observer):
    """Simulates dispatching a transactional email to the customer."""

    def update(self, event: str, payload: dict) -> str:
        customer = payload.get("customer", "Customer")
        order_id = payload.get("order_id", "N/A")
        msg = (
            f"📧 EMAIL → {customer}: "
            f"Your order #{order_id} status is now '{event}'."
        )
        return msg


class SMSNotificationObserver(Observer):
    """Simulates sending an SMS alert via a gateway."""

    def update(self, event: str, payload: dict) -> str:
        phone = payload.get("phone", "+92-XXX-XXXXXXX")
        order_id = payload.get("order_id", "N/A")
        msg = (
            f"📱 SMS → {phone}: "
            f"NexOrder: Order #{order_id} update — {event}."
        )
        return msg


class WarehouseObserver(Observer):
    """Notifies the warehouse system to update stock or prepare shipment."""

    def update(self, event: str, payload: dict) -> str:
        order_id = payload.get("order_id", "N/A")
        product = payload.get("product", "item")
        if event == "confirmed":
            action = f"Reserve stock for '{product}'"
        elif event == "shipped":
            action = f"Mark '{product}' as dispatched"
        elif event == "cancelled":
            action = f"Return '{product}' to shelf"
        else:
            action = f"Log event '{event}' for '{product}'"
        msg = f"🏭 WAREHOUSE → Order #{order_id}: {action}."
        return msg


class AnalyticsObserver(Observer):
    """Records events to an analytics pipeline (BigQuery / Amplitude sim)."""

    def update(self, event: str, payload: dict) -> str:
        order_id = payload.get("order_id", "N/A")
        total = payload.get("total", 0.0)
        msg = (
            f"📊 ANALYTICS → Event '{event}' recorded for "
            f"Order #{order_id} (value: ${total:.2f})."
        )
        return msg


# ─── Concrete Subject (Order Publisher) ────────────────────────────────────────

class OrderSubject(Subject):
    """
    Observable order entity.
    Maintains a list of observers and broadcasts state changes.
    """

    VALID_STATUSES = ("pending", "confirmed", "processing", "shipped", "delivered", "cancelled")

    def __init__(self, order_id: str) -> None:
        self.order_id: str = order_id
        self._status: str = "pending"
        self._observers: list[Observer] = []

    # ── Subject contract ──────────────────────────────────────────────────────

    def attach(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        self._observers.remove(observer)

    def notify(self, event: str, payload: dict) -> list[str]:
        """Broadcast event; collect and return log lines from all observers."""
        logs: list[str] = []
        for obs in self._observers:
            logs.append(obs.update(event, payload))
        return logs

    # ── Domain logic ──────────────────────────────────────────────────────────

    @property
    def status(self) -> str:
        return self._status

    def change_status(self, new_status: str, extra_payload: dict | None = None) -> list[str]:
        """
        Transition order to new_status and fire notifications.

        Args:
            new_status:    Target status string.
            extra_payload: Additional context merged into the event payload.

        Returns:
            List of log strings produced by all observers.

        Raises:
            ValueError: If new_status is not in VALID_STATUSES.
        """
        if new_status not in self.VALID_STATUSES:
            raise ValueError(
                f"Invalid status '{new_status}'. "
                f"Valid: {self.VALID_STATUSES}"
            )
        self._status = new_status
        payload = {"order_id": self.order_id, "status": new_status}
        if extra_payload:
            payload.update(extra_payload)
        return self.notify(new_status, payload)


# ─── Default observer set ──────────────────────────────────────────────────────

def build_default_subject(order_id: str) -> OrderSubject:
    """Create an OrderSubject pre-loaded with all four observers."""
    subject = OrderSubject(order_id)
    subject.attach(EmailNotificationObserver())
    subject.attach(SMSNotificationObserver())
    subject.attach(WarehouseObserver())
    subject.attach(AnalyticsObserver())
    return subject

"""
routes/main.py
==============
Flask Blueprint — all HTTP endpoints for NexOrder demo.
Each route exercises one or more design patterns and returns JSON.
"""

import uuid
from flask import Blueprint, request, jsonify

from core.patterns.factory   import AccountFactory
from core.patterns.decorator import build_order, DECORATOR_LABELS
from core.patterns.strategy  import get_strategy, STRATEGY_REGISTRY
from core.patterns.observer  import build_default_subject

bp = Blueprint("main", __name__)


# ─── Factory Demo ──────────────────────────────────────────────────────────────

@bp.route("/api/create-user", methods=["POST"])
def create_user():
    """POST /api/create-user  →  Factory Method demo."""
    data      = request.get_json(force=True)
    user_type = data.get("user_type", "customer")
    name      = data.get("name", "Anonymous")
    email     = data.get("email", "anon@nexorder.io")

    try:
        user = AccountFactory.create_user(user_type, name, email)
        return jsonify({
            "success":     True,
            "pattern":     "Factory Method",
            "user":        user.get_dashboard_data(),
            "permissions": user.get_permissions(),
        })
    except ValueError as exc:
        return jsonify({"success": False, "error": str(exc)}), 400


# ─── Decorator Demo ────────────────────────────────────────────────────────────

@bp.route("/api/build-order", methods=["POST"])
def build_order_route():
    """POST /api/build-order  →  Decorator Pattern demo."""
    data         = request.get_json(force=True)
    product      = data.get("product", "Wireless Headphones")
    base_price   = float(data.get("base_price", 99.99))
    add_ons      = data.get("add_ons", [])           # e.g. ["express","insurance"]

    order = build_order(product, base_price, add_ons)

    return jsonify({
        "success":     True,
        "pattern":     "Decorator",
        "description": order.get_description(),
        "cost":        round(order.get_cost(), 2),
        "add_ons_applied": add_ons,
    })


# ─── Strategy Demo ─────────────────────────────────────────────────────────────

@bp.route("/api/checkout", methods=["POST"])
def checkout():
    """POST /api/checkout  →  Strategy Pattern demo."""
    data          = request.get_json(force=True)
    subtotal      = float(data.get("subtotal", 150.00))
    strategy_key  = data.get("strategy", "none")

    strategy      = get_strategy(strategy_key)
    final_price   = strategy.apply_discount(subtotal)
    savings       = round(subtotal - final_price, 2)

    return jsonify({
        "success":       True,
        "pattern":       "Strategy",
        "strategy_used": strategy.get_label(),
        "subtotal":      subtotal,
        "final_price":   final_price,
        "savings":       savings,
    })


# ─── Observer Demo ─────────────────────────────────────────────────────────────

@bp.route("/api/update-order-status", methods=["POST"])
def update_order_status():
    """POST /api/update-order-status  →  Observer Pattern demo."""
    data       = request.get_json(force=True)
    order_id   = data.get("order_id", str(uuid.uuid4())[:8].upper())
    new_status = data.get("status", "confirmed")
    customer   = data.get("customer", "Ali Hassan")
    phone      = data.get("phone", "+92-300-1234567")
    product    = data.get("product", "Product")
    total      = float(data.get("total", 0.0))

    subject = build_default_subject(order_id)
    logs = subject.change_status(new_status, {
        "customer": customer,
        "phone":    phone,
        "product":  product,
        "total":    total,
    })

    return jsonify({
        "success":    True,
        "pattern":    "Observer",
        "order_id":   order_id,
        "new_status": new_status,
        "notifications_fired": len(logs),
        "logs":       logs,
    })


# ─── Meta endpoints ────────────────────────────────────────────────────────────

@bp.route("/api/meta", methods=["GET"])
def meta():
    """GET /api/meta  →  returns available options for the UI."""
    return jsonify({
        "user_types":      AccountFactory.available_types(),
        "decorator_labels": DECORATOR_LABELS,
        "strategies":      {k: v.get_label() for k, v in STRATEGY_REGISTRY.items()},
        "order_statuses":  list(["pending","confirmed","processing","shipped","delivered","cancelled"]),
    })

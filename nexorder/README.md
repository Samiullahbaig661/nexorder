# NexOrder — Advanced E-Commerce & Logistics Engine
### Software Design & Architecture (SDA) — 4 Gang-of-Four Patterns

---

## Project Structure

```
nexorder/
│
├── app.py                          # Flask app factory + entry point
├── requirements.txt
│
├── core/
│   ├── interfaces.py               # All Abstract Base Classes (ABCs)
│   └── patterns/
│       ├── factory.py              # ① Factory Method
│       ├── decorator.py            # ② Decorator Pattern
│       ├── strategy.py             # ③ Strategy Pattern
│       └── observer.py             # ④ Observer Pattern
│
├── routes/
│   └── main.py                     # Flask Blueprint — all API endpoints
│
└── templates/
    └── index.html                  # Bootstrap 5 + dark-theme UI
```

---

## Design Patterns Implemented

### ① Factory Method (Creational)
**File:** `core/patterns/factory.py`

`AccountFactory.create_user(user_type, name, email)` returns a concrete
`UserInterface` subclass without the caller knowing which class was built.

| Role     | Class         | Theme  |
|----------|---------------|--------|
| customer | CustomerUser  | Blue   |
| vendor   | VendorUser    | Green  |
| admin    | AdminUser     | Purple |

**SOLID principle:** Dependency Inversion — callers depend on `UserInterface`, not concrete classes.

---

### ② Decorator Pattern (Structural)
**File:** `core/patterns/decorator.py`

`BaseOrder` is wrapped at runtime by any combination of:

| Decorator                  | Cost      |
|----------------------------|-----------|
| ExpressDeliveryDecorator   | +$15.00   |
| InsuranceDecorator         | +2% (min $3) |
| GiftWrapDecorator          | +$5.00    |
| CarbonNeutralDecorator     | +$2.00    |

Chain example: `BaseOrder → Insurance → Express → GiftWrap`

**SOLID principle:** Open/Closed — new add-ons are new classes, not edits to existing ones.

---

### ③ Strategy Pattern (Behavioral)
**File:** `core/patterns/strategy.py`

`DiscountStrategy` ABC is implemented by 6 concrete strategies. The checkout
pipeline calls `strategy.apply_discount(total)` — zero coupling to specific logic.

| Strategy Key  | Label                        |
|---------------|------------------------------|
| none          | No Discount                  |
| black_friday  | 🖤 Black Friday (30% Off)    |
| first_order   | 🎉 First Order (15% Off)     |
| seasonal      | 🌸 Seasonal (5–20% Tiered)   |
| percent_10    | 10% Off                      |
| flat_20       | $20 Flat Off                 |

**SOLID principle:** Open/Closed + Liskov Substitution.

---

### ④ Observer Pattern (Behavioral)
**File:** `core/patterns/observer.py`

`OrderSubject.change_status(new_status)` broadcasts to all attached observers:

| Observer                    | Action                         |
|-----------------------------|--------------------------------|
| EmailNotificationObserver   | Sends transactional email      |
| SMSNotificationObserver     | Sends SMS via gateway          |
| WarehouseObserver           | Updates stock / dispatch       |
| AnalyticsObserver           | Logs event to analytics system |

**SOLID principle:** Open/Closed — new observers attach without touching Subject.

---

## Running Locally

```bash
cd nexorder
pip install -r requirements.txt
python app.py
# → http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint                      | Pattern   |
|--------|-------------------------------|-----------|
| POST   | `/api/create-user`            | Factory   |
| POST   | `/api/build-order`            | Decorator |
| POST   | `/api/checkout`               | Strategy  |
| POST   | `/api/update-order-status`    | Observer  |
| GET    | `/api/meta`                   | (all)     |

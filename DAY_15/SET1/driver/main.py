from functools import reduce, partial


# Task 1: Validation callables
def valid_amount(order):
    return order["amount"] > 0


def valid_pincode(order):
    return len(order["pincode"]) == 6 and order["pincode"].isdigit()


def stock_available(order):
    return order["stock"] > 0


def coupon_not_expired(order):
    return not order["coupon_expired"]


def payment_allowed(order):
    return order["payment_mode"] in {"UPI", "CARD", "COD"}


# Task 2: Combine validation rules
def and_(*rules):
    return lambda order: all(rule(order) for rule in rules)


def or_(*rules):
    return lambda order: any(rule(order) for rule in rules)


def negate(rule):
    return lambda order: not rule(order)


valid_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed,
)

online_payment = or_(
    lambda order: order["payment_mode"] == "UPI",
    lambda order: order["payment_mode"] == "CARD",
)
not_cod = negate(lambda order: order["payment_mode"] == "COD")

orders = [
    {"order_id": 101, "amount": 1500, "pincode": "600001", "stock": 5, "coupon_expired": False, "payment_mode": "UPI"},
    {"order_id": 102, "amount": 0, "pincode": "600002", "stock": 3, "coupon_expired": False, "payment_mode": "CARD"},
    {"order_id": 103, "amount": 800, "pincode": "600003", "stock": 0, "coupon_expired": False, "payment_mode": "COD"},
    {"order_id": 104, "amount": 1200, "pincode": "600004", "stock": 2, "coupon_expired": True, "payment_mode": "UPI"},
    {"order_id": 105, "amount": 500, "pincode": "600005", "stock": 4, "coupon_expired": False, "payment_mode": "CARD"},
    {"order_id": 106, "amount": 980, "pincode": "123", "stock": 2, "coupon_expired": False, "payment_mode": "COD"},
    {"order_id": 107, "amount": 2000, "pincode": "600007", "stock": 8, "coupon_expired": False, "payment_mode": "UPI"},
    {"order_id": 108, "amount": 700, "pincode": "600008", "stock": 1, "coupon_expired": False, "payment_mode": "CASH"},
    {"order_id": 109, "amount": 1100, "pincode": "600009", "stock": 3, "coupon_expired": False, "payment_mode": "CARD"},
    {"order_id": 110, "amount": 300, "pincode": "600010", "stock": 2, "coupon_expired": False, "payment_mode": "UPI"},
]

valid_orders = list(filter(valid_order, orders))
print("Valid Order IDs:")
for order in valid_orders:
    print(order["order_id"])

print("\nOnline Payment Eligible Orders:")
print([order["order_id"] for order in filter(online_payment, orders)])

print("\nOrders Not Using COD:")
print([order["order_id"] for order in filter(not_cod, orders)])


# Task 3: Map and reduce
def calculate_payable(order):
    return order["amount"] * 1.05


payable_amounts = list(map(calculate_payable, valid_orders))
print("\nPayable Amounts:", payable_amounts)

total_payable = reduce(lambda total, amount: total + amount, payable_amounts, 0)
print("Total Payable:", total_payable)

highest_order = reduce(lambda highest, current: max(highest, current), payable_amounts)
print("Highest Order Value:", highest_order)


# Task 4: Partial tax calculators
def calculate_tax(amount, tax_rate):
    return amount + (amount * tax_rate / 100)


tamil_nadu_tax = partial(calculate_tax, tax_rate=5)
karnataka_tax = partial(calculate_tax, tax_rate=8)
kerala_tax = partial(calculate_tax, tax_rate=10)

amount = 1000
print("\nState Tax Calculators:")
print("Tamil Nadu:", tamil_nadu_tax(amount))
print("Karnataka:", karnataka_tax(amount))
print("Kerala:", kerala_tax(amount))


# Task 5: Guard clause, None handling and walrus operator
class Order:
    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount


def calculate_discount(order):
    if order.amount <= 1000:
        return 0
    return order.amount * 0.10


def find_order_by_id(orders: list[Order], order_id: int) -> Order | None:
    for order in orders:
        if order.order_id == order_id:
            return order
    return None


order_records = [
    Order(101, 1500),
    Order(102, 800),
    Order(103, 2000),
]

print("\nDiscount Calculation:")
for order in order_records:
    print(order.order_id, calculate_discount(order))

print("\nFind Order Using Walrus Operator:")
if (order := find_order_by_id(order_records, 102)) is not None:
    print("Order Found:", order.order_id)
    print("Amount:", order.amount)
else:
    print("Order Not Found")

print("\nSearch Missing Order:")
if (order := find_order_by_id(order_records, 999)) is not None:
    print("Order Found:", order.order_id)
else:
    print("Order Not Found")

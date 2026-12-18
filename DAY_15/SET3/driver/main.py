from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo


# Task 1: Calculate due date and overdue days
invoice_date = date(2026, 11, 1)
due_date = invoice_date + timedelta(days=30)
today = date(2026, 12, 5)
overdue_days = max(0, (today - due_date).days)

print("TASK 1: DUE DATE CALCULATION")
print("Invoice Date:", invoice_date)
print("Due Date:", due_date)
print("Overdue Days:", overdue_days)

for check_date in [date(2026, 11, 30), date(2026, 12, 1), date(2026, 12, 5)]:
    days = max(0, (check_date - due_date).days)
    print(check_date, "->", days, "days overdue")


# Task 2: Convert timestamps between time zones
print("\nTASK 2: TIME ZONE CONVERSION")
utc_times = [
    datetime(2026, 1, 15, 10, 30, tzinfo=timezone.utc),
    datetime(2026, 3, 15, 10, 30, tzinfo=timezone.utc),
    datetime(2026, 7, 15, 10, 30, tzinfo=timezone.utc),
    datetime(2026, 11, 1, 10, 30, tzinfo=timezone.utc),
    datetime(2026, 12, 2, 10, 30, tzinfo=timezone.utc),
]

india = ZoneInfo("Asia/Kolkata")
new_york = ZoneInfo("America/New_York")

for utc_time in utc_times:
    print("\nUTC:", utc_time)
    print("India:", utc_time.astimezone(india))
    print("New York:", utc_time.astimezone(new_york))

naive_time = datetime(2026, 12, 2, 10, 30)
aware_time = datetime(2026, 12, 2, 10, 30, tzinfo=timezone.utc)
print("\nNaive datetime:", naive_time)
print("Aware datetime:", aware_time)


# Task 3: Find the next working day
def next_working_day(current_date: date, holidays: set[date]) -> date:
    next_date = current_date + timedelta(days=1)
    while next_date.weekday() >= 5 or next_date in holidays:
        next_date += timedelta(days=1)
    return next_date


print("\nTASK 3: NEXT WORKING DAY")
holidays = {date(2026, 12, 5), date(2026, 12, 7)}
test_dates = [
    date(2026, 12, 4),
    date(2026, 12, 5),
    date(2026, 12, 6),
    date(2026, 12, 7),
    date(2026, 12, 8),
]

for current_date in test_dates:
    print(current_date, "->", next_working_day(current_date, holidays))


# Task 4: Find invoice using a class and safe lookup
class Invoice:
    def __init__(self, invoice_id: int, customer: str, amount: float):
        self.invoice_id = invoice_id
        self.customer = customer
        self.amount = amount


invoices = [
    Invoice(101, "Asha", 5000),
    Invoice(102, "Ravi", 7500),
    Invoice(103, "Kumar", 6000),
]


def find_invoice_by_id(invoice_list: list[Invoice], invoice_id: int) -> Invoice | None:
    for invoice in invoice_list:
        if invoice.invoice_id == invoice_id:
            return invoice
    return None


def display_invoice(invoice: Invoice | None) -> None:
    if invoice is None:
        print("Invoice not found")
        return
    print("Invoice ID:", invoice.invoice_id)
    print("Customer:", invoice.customer)
    print("Amount: Rs.", invoice.amount)


print("\nTASK 4: INVOICE SEARCH")
result = find_invoice_by_id(invoices, 102)
display_invoice(result)

result = find_invoice_by_id(invoices, 105)
display_invoice(result)


# Task 5: Sort overdue invoices using sorted() and lambda
print("\nTASK 5: SORT OVERDUE INVOICES")
overdue_invoices = [
    {"invoice_id": 101, "customer": "Asha", "days_overdue": 10, "amount": 5000},
    {"invoice_id": 102, "customer": "Ravi", "days_overdue": 5, "amount": 8000},
    {"invoice_id": 103, "customer": "Kumar", "days_overdue": 10, "amount": 9000},
    {"invoice_id": 104, "customer": "Priya", "days_overdue": 3, "amount": 4000},
    {"invoice_id": 105, "customer": "Arun", "days_overdue": 5, "amount": 6000},
]

sorted_invoices = sorted(
    overdue_invoices,
    key=lambda invoice: (invoice["days_overdue"], invoice["amount"]),
    reverse=True,
)

for invoice in sorted_invoices:
    print(invoice)

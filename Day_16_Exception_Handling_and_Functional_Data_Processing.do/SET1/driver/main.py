"""Payment File Ingestion: validation, custom exceptions and reporting."""
import csv
from collections import Counter
from functools import partial, reduce
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"
INPUT_FILE = SRC_DIR / "payments.csv"
VALID_FILE = SRC_DIR / "valid_payments.csv"
ERROR_FILE = SRC_DIR / "payment_error_summary.txt"
AUDIT_FILE = SRC_DIR / "audit.log"


class PaymentError(Exception):
    """Base exception for payment processing errors."""


class ValidationError(PaymentError):
    """Base exception for invalid payment data."""


class ReconciliationError(PaymentError):
    """Raised when a payment cannot be reconciled."""


class InvalidAmountError(ValidationError):
    """Raised when amount is not numeric or is not positive."""


class AuditLog:
    """Context manager that records the start and end of a processing run."""

    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = self.filename.open("w", encoding="utf-8")
        self.file.write("Payment processing started\n")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type:
            self.file.write(f"Processing stopped: {exc_type.__name__}: {exc_value}\n")
        self.file.write("Payment processing finished\n")
        self.file.close()
        return False


def generate_payment_file():
    """Create a deterministic CSV containing 200 sample payment rows."""
    modes = ["UPI", "CARD", "NETBANKING"]
    with INPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["payment_id", "payment_mode", "amount"])
        for i in range(1, 201):
            payment_id = f"P{i:03d}"
            mode = modes[(i - 1) % len(modes)]
            amount = 1000 + i * 10
            if i == 10:
                amount = "abc"
            elif i == 20:
                amount = -500
            elif i == 30:
                payment_id = ""
            elif i == 40:
                payment_id = "P039"
            writer.writerow([payment_id, mode, amount])


def get_required_field(row, field):
    value = row.get(field)
    if value is None or str(value).strip() == "":
        raise KeyError(f"Missing required field: {field}")
    return str(value).strip()


def validate_amount(value):
    try:
        amount = float(value)
    except (TypeError, ValueError) as error:
        raise InvalidAmountError("Amount must be numeric") from error
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero")
    return amount


def process_payments():
    generate_payment_file()
    valid_payments = []
    failures = []
    processed_ids = set()

    with AuditLog(AUDIT_FILE) as log:
        with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row_number, row in enumerate(reader, start=2):
                payment_id = ""
                try:
                    payment_id = get_required_field(row, "payment_id")
                    payment_mode = get_required_field(row, "payment_mode")
                    amount = validate_amount(row.get("amount"))

                    if payment_id in processed_ids:
                        raise ReconciliationError("Duplicate payment ID")

                    payment = {
                        "payment_id": payment_id,
                        "payment_mode": payment_mode,
                        "amount": amount,
                    }
                    valid_payments.append(payment)
                    processed_ids.add(payment_id)
                    log.write(f"{payment_id} - Payment processed successfully\n")

                except KeyError as error:
                    error_type, message = "KeyError", str(error)
                except InvalidAmountError as error:
                    error_type, message = "InvalidAmountError", str(error)
                except ReconciliationError as error:
                    error_type, message = "ReconciliationError", str(error)
                except ValidationError as error:
                    error_type, message = "ValidationError", str(error)
                except PaymentError as error:
                    error_type, message = "PaymentError", str(error)
                else:
                    continue

                failures.append({
                    "row": row_number,
                    "payment_id": payment_id or row.get("payment_id", ""),
                    "error": error_type,
                    "message": message,
                })
                log.write(f"Row {row_number} - {error_type}: {message}\n")

    with VALID_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["payment_id", "payment_mode", "amount"])
        writer.writeheader()
        writer.writerows(valid_payments)

    failure_counts = Counter(item["error"] for item in failures)
    payment_modes = {item["payment_mode"] for item in valid_payments}
    total_by_mode = {
        mode: sum(item["amount"] for item in valid_payments if item["payment_mode"] == mode)
        for mode in sorted(payment_modes)
    }

    with ERROR_FILE.open("w", encoding="utf-8") as file:
        file.write("PAYMENT ERROR SUMMARY\n")
        file.write("=====================\n")
        file.write(f"Total input rows: 200\n")
        file.write(f"Successful payments: {len(valid_payments)}\n")
        file.write(f"Failed payments: {len(failures)}\n\n")
        file.write("FAILURE COUNT BY ERROR TYPE:\n")
        for error_type, count in sorted(failure_counts.items()):
            file.write(f"{error_type}: {count}\n")
        file.write("\nTOTAL AMOUNT BY PAYMENT MODE:\n")
        for mode, total in total_by_mode.items():
            file.write(f"{mode}: Rs. {total:.2f}\n")
        file.write("\nFAILED ROW DETAILS:\n")
        for failure in failures:
            file.write(
                f"Row {failure['row']} | Payment ID: {failure['payment_id']} | "
                f"{failure['error']} | {failure['message']}\n"
            )

    print("PAYMENT PROCESSING SUMMARY")
    print(f"Total input rows: 200")
    print(f"Successful payments: {len(valid_payments)}")
    print(f"Failed payments: {len(failures)}")
    print("\nFAILURE COUNT BY ERROR TYPE:")
    for error_type, count in sorted(failure_counts.items()):
        print(f"{error_type}: {count}")
    print("\nTOTAL AMOUNT BY PAYMENT MODE:")
    for mode, total in total_by_mode.items():
        print(f"{mode}: Rs. {total:.2f}")

    # Map and reduce: calculate payable values, total and highest order.
    payable_amounts = list(map(lambda payment: payment["amount"] * 1.05, valid_payments))
    total_payable = reduce(lambda total, amount: total + amount, payable_amounts, 0)
    highest_order = reduce(lambda highest, current: max(highest, current), payable_amounts)
    print("\nMAP AND REDUCE")
    print("Payable amount count:", len(payable_amounts))
    print("Total payable:", round(total_payable, 2))
    print("Highest payable order:", round(highest_order, 2))

    # Partial functions reuse one tax calculation with different rates.
    def calculate_tax(amount, tax_rate):
        return amount + (amount * tax_rate / 100)

    tamil_nadu_tax = partial(calculate_tax, tax_rate=5)
    karnataka_tax = partial(calculate_tax, tax_rate=8)
    kerala_tax = partial(calculate_tax, tax_rate=10)
    sample_amount = 1000
    print("\nPARTIAL TAX CALCULATORS")
    print("Tamil Nadu:", tamil_nadu_tax(sample_amount))
    print("Karnataka:", karnataka_tax(sample_amount))
    print("Kerala:", kerala_tax(sample_amount))

    # Guard clause and walrus operator for safe order lookup.
    class Order:
        def __init__(self, order_id, amount):
            self.order_id = order_id
            self.amount = amount

    def calculate_discount(order):
        if order.amount <= 1000:
            return 0
        return order.amount * 0.10

    def find_order_by_id(order_list, order_id):
        for order in order_list:
            if order.order_id == order_id:
                return order
        return None

    order_records = [Order(101, 1500), Order(102, 800), Order(103, 2000)]
    print("\nGUARD CLAUSE DISCOUNTS")
    for order in order_records:
        print(order.order_id, round(calculate_discount(order), 2))

    print("\nWALRUS OPERATOR LOOKUP")
    if (found_order := find_order_by_id(order_records, 102)) is not None:
        print("Order Found:", found_order.order_id)
        print("Amount:", found_order.amount)
    else:
        print("Order Not Found")

    if (missing_order := find_order_by_id(order_records, 999)) is not None:
        print("Order Found:", missing_order.order_id)
    else:
        print("Order Not Found")

    print("\nReports generated successfully.")
    print(f"Input file: {INPUT_FILE.name}")
    print(f"Validated file: {VALID_FILE.name}")
    print(f"Error report: {ERROR_FILE.name}")


if __name__ == "__main__":
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    process_payments()

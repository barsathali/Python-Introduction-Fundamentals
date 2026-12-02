from dataclasses import dataclass
from io import StringIO
from time import perf_counter
from typing import Final, Protocol

TAX_RATE: Final[float] = 0.18

@dataclass
class InvoiceLine:
    description: str
    quantity: int
    unit_price: float
    @property
    def total(self) -> float:
        return self.quantity * self.unit_price
    def __str__(self) -> str:
        return f"{self.description} x {self.quantity}: ₹{self.total:,.2f}"
    def __repr__(self) -> str:
        return f"InvoiceLine(description={self.description!r}, quantity={self.quantity!r}, unit_price={self.unit_price!r})"

class Invoice:
    def __init__(self, invoice_no: str, customer: str, lines: list[InvoiceLine]) -> None:
        self.invoice_no, self.customer, self.lines = invoice_no, customer, lines
    @property
    def subtotal(self) -> float:
        return sum(line.total for line in self.lines)
    @property
    def tax(self) -> float:
        return self.subtotal * TAX_RATE
    @property
    def grand_total(self) -> float:
        return self.subtotal + self.tax
    def render(self) -> str:
        rows = "\n".join(f"{line.description:<28} {line.quantity:>5} {line.unit_price:>12,.2f} {line.total:>14,.2f}" for line in self.lines)
        return f"""INVOICE: {self.invoice_no}
Customer: {self.customer}
----------------------------------------------------------------
{'Item':<28} {'Qty':>5} {'Unit price':>12} {'Line total':>14}
----------------------------------------------------------------
{rows}
----------------------------------------------------------------
{'Subtotal':>49} ₹{self.subtotal:,.2f}
{'Tax (18%)':>49} ₹{self.tax:,.2f}
{'Grand total':>49} ₹{self.grand_total:,.2f}
"""
    def __str__(self) -> str:
        return f"Invoice {self.invoice_no} for {self.customer}: ₹{self.grand_total:,.2f}"
    def __repr__(self) -> str:
        return f"Invoice(invoice_no={self.invoice_no!r}, customer={self.customer!r}, lines={self.lines!r})"

class Printable(Protocol):
    def to_text(self) -> str: ...

class InvoicePrintable:
    def to_text(self) -> str:
        return "InvoicePrintable: ready to print"

class ReportPrintable:
    def to_text(self) -> str:
        return "ReportPrintable: ready to print"

def build_plus(parts: list[str]) -> tuple[str, float]:
    start = perf_counter()
    result = ""
    for part in parts:
        result += part
    return result, perf_counter() - start

def build_join(parts: list[str]) -> tuple[str, float]:
    start = perf_counter()
    return "".join(parts), perf_counter() - start

def build_stringio(parts: list[str]) -> tuple[str, float]:
    start = perf_counter()
    stream = StringIO()
    for part in parts:
        stream.write(part)
    return stream.getvalue(), perf_counter() - start

def main() -> None:
    print("INVOICE TEXT FORMATTER")
    lines = [InvoiceLine("Laptop stand", 2, 1250.00), InvoiceLine("USB-C cable", 3, 450.00), InvoiceLine("Wireless mouse", 1, 899.00)]
    invoice = Invoice("INV-2026-001", "Asha Kumar", lines)
    print(invoice.render())
    print(f"str(invoice): {invoice}")
    print(f"repr(invoice): {invoice!r}")
    print(f"str(line): {lines[0]}")
    print(f"repr(line): {lines[0]!r}")

    print("BENCHMARK: 1,000 LINE ITEMS")
    parts = [f"Line {n:04d}: sample invoice item\n" for n in range(1, 1001)]
    results = [("+= ", *build_plus(parts)), ("join()", *build_join(parts)), ("StringIO", *build_stringio(parts))]
    assert len({result[1] for result in results}) == 1
    print(f"{'Method':<12} {'Seconds':>12} {'Characters':>12}")
    for method, value, elapsed in results:
        print(f"{method:<12} {elapsed:>12.6f} {len(value):>12}")

    print("\nPRINTABLE PROTOCOL")
    for item in (InvoicePrintable(), ReportPrintable()):
        print(item.to_text())
    print(f"\nTax rate: {TAX_RATE:.0%} (typing.Final)")

if __name__ == "__main__":
    main()

from dataclasses import dataclass
from typing import NamedTuple, Protocol
import sys

def normalize_email(email: str) -> str:
    return email.strip().casefold()

class Customer:
    def __init__(self, name: str, email: str, phone: str = "") -> None:
        self.name = " ".join(name.strip().split())
        self.email = normalize_email(email)
        self.phone = phone.strip()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self) -> int:
        return hash(self.email)

    def __repr__(self) -> str:
        return f"Customer(name={self.name!r}, email={self.email!r})"

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"

    @classmethod
    def from_csv_line(cls, line: str) -> "Customer":
        name, email, phone = (part.strip() for part in line.split(",", 2))
        return cls(name, email, phone)

    @staticmethod
    def is_valid_email(email: str) -> bool:
        value = normalize_email(email)
        return "@" in value and "." in value.rsplit("@", 1)[-1]

@dataclass(frozen=True)
class FrozenCustomer:
    name: str
    email: str
    def __post_init__(self) -> None:
        object.__setattr__(self, "email", normalize_email(self.email))

class CustomerTuple(NamedTuple):
    name: str
    email: str

class Notifier(Protocol):
    def send(self, recipient: str, message: str) -> str: ...

class EmailNotifier:
    def send(self, recipient: str, message: str) -> str:
        return f"Email to {recipient}: {message}"

class SmsNotifier:
    def send(self, recipient: str, message: str) -> str:
        return f"SMS to {recipient}: {message}"

def clean_name(value: str) -> tuple[str, str]:
    cleaned = " ".join(value.strip().split()).title()
    parts = cleaned.split(" ", 1)
    return parts[0], parts[1] if len(parts) > 1 else ""

def mask_phone(phone: str) -> str:
    digits = "".join(ch for ch in phone if ch.isdigit())
    return "*" * max(0, len(digits) - 4) + digits[-4:]

def main() -> None:
    print("CUSTOMER MASTER DE-DUPLICATION")
    incoming = [
        Customer("Asha Kumar", " ASHA@example.com ", "9876543210"),
        Customer("Asha K.", "asha@example.com", "9876500000"),
        Customer("Ravi Das", "RAVI@example.com", "9123456780"),
    ]
    unique = set(incoming)
    print(f"Received: {len(incoming)} records")
    print(f"Unique by normalized email: {len(unique)}")
    for item in sorted(unique, key=lambda customer: customer.email):
        print(f"- {item} | repr={item!r}")

    print("\nVALUE OBJECTS")
    regular = Customer("Asha", "ASHA@example.com")
    frozen = FrozenCustomer("Asha", " ASHA@example.com ")
    named = CustomerTuple("Asha", "asha@example.com")
    print(f"Regular class has __dict__: {hasattr(regular, '__dict__')}")
    print(f"Frozen dataclass hash: {hash(frozen)}")
    print(f"NamedTuple is tuple-like: {isinstance(named, tuple)}")
    print(f"Shallow sizes (bytes): class={sys.getsizeof(regular)}, frozen={sys.getsizeof(frozen)}, NamedTuple={sys.getsizeof(named)}")
    print("Sizes are interpreter-dependent and exclude referenced objects.")

    print("\nSTRING HANDLING")
    raw = "  aSHA   kumAR  "
    cleaned = " ".join(raw.strip().split()).title()
    print(f"Original remains: {raw!r}")
    print(f"Cleaned: {cleaned!r}")
    print(f"Split name: {clean_name(raw)}")
    print(f"Masked phone: {mask_phone('+91 98765 43210')}")
    first = "customer"
    second = "".join(["cus", "tomer"])
    print(f"Equal values: {first == second}; identical objects: {first is second}")
    print("Use == for values; do not depend on interning or id().")

    print("\nPROTOCOL")
    for notifier in (EmailNotifier(), SmsNotifier()):
        print(notifier.send("asha@example.com", "Welcome!"))

    print("\nCLASS AND STATIC METHODS")
    customer = Customer.from_csv_line("Meena Rao, MEENA@example.com, 9000012345")
    print(customer)
    print(f"Email valid: {Customer.is_valid_email(customer.email)}")

if __name__ == "__main__":
    main()

from abc import ABC, abstractmethod
from enum import Enum

class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"

class Policy(ABC):
    def __init__(self, policy_number: str, holder: str, status: PolicyStatus):
        self._policy_number: str = ""
        self.policy_number = policy_number
        self.holder: str = holder
        self.status: PolicyStatus = status

    @property
    def policy_number(self) -> str:
        return self._policy_number

    @policy_number.setter
    def policy_number(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Policy number cannot be empty.")
        self._policy_number = value

    @abstractmethod
    def calculate_premium(self) -> float:
        pass

class MotorPolicy(Policy):
    def __init__(self, policy_number: str, holder: str, status: PolicyStatus, vehicle_value: float):
        super().__init__(policy_number, holder, status)
        self.vehicle_value = vehicle_value

    def calculate_premium(self) -> float:
        return self.vehicle_value * 0.03

class HealthPolicy(Policy):
    def __init__(self, policy_number: str, holder: str, status: PolicyStatus, age: int, coverage: float):
        super().__init__(policy_number, holder, status)
        self.age = age
        self.coverage = coverage

    def calculate_premium(self) -> float:
        age_factor = 1.0 + max(self.age - 40, 0) * 0.02
        return self.coverage * 0.01 * age_factor

class TravelPolicy(Policy):
    def __init__(self, policy_number: str, holder: str, status: PolicyStatus, days: int, destination_risk: float):
        super().__init__(policy_number, holder, status)
        self.days = days
        self.destination_risk = destination_risk

    def calculate_premium(self) -> float:
        return self.days * 250.0 * self.destination_risk

# New class added without changing the original policy subclasses (Open/Closed Principle).
class HomePolicy(Policy):
    def __init__(self, policy_number: str, holder: str, status: PolicyStatus, home_value: float):
        super().__init__(policy_number, holder, status)
        self.home_value = home_value

    def calculate_premium(self) -> float:
        return self.home_value * 0.005

def main() -> None:
    policies: list[Policy] = [
        MotorPolicy("M-101", "Arun", PolicyStatus.ACTIVE, 800000),
        HealthPolicy("H-102", "Bala", PolicyStatus.ACTIVE, 45, 500000),
        TravelPolicy("T-103", "Chitra", PolicyStatus.ACTIVE, 7, 1.2),
        MotorPolicy("M-104", "Divya", PolicyStatus.DRAFT, 600000),
        HealthPolicy("H-105", "Eshan", PolicyStatus.LAPSED, 35, 300000),
        TravelPolicy("T-106", "Farah", PolicyStatus.ACTIVE, 12, 1.5),
        MotorPolicy("M-107", "Gokul", PolicyStatus.CANCELLED, 450000),
        HealthPolicy("H-108", "Hema", PolicyStatus.ACTIVE, 60, 750000),
    ]
    # Runtime polymorphism: the same loop calls each subclass's implementation.
    print("INSURANCE POLICY PREMIUM REPORT")
    for policy in policies:
        print(f"{policy.policy_number:<8} {policy.holder:<8} {policy.status.value:<10} ₹{policy.calculate_premium():,.2f}")

    # Nested list: rows represent regions and columns represent Jan, Feb, Mar.
    collections: list[list[float]] = [
        [12000, 15000, 13500],
        [18000, 17500, 19000],
        [9000, 11000, 10500],
    ]
    regions = ["North", "South", "West"]
    months = ["Jan", "Feb", "Mar"]
    print("\\nMONTHLY COLLECTION BY REGION")
    for index, row in enumerate(collections):
        print(f"{regions[index]}: row total ₹{sum(row):,.2f}")
    for col, month in enumerate(months):
        total = sum(row[col] for row in collections)
        print(f"{month} column total: ₹{total:,.2f}")
    print(f"Overall total: ₹{sum(sum(row) for row in collections):,.2f}")

    home = HomePolicy("HM-109", "Irfan", PolicyStatus.ACTIVE, 4000000)
    print(f"New Home policy {home.policy_number}: ₹{home.calculate_premium():,.2f}")

if __name__ == "__main__":
    main()

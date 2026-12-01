from abc import ABC, abstractmethod
from enum import Enum

class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"

class Vehicle(ABC):
    def __init__(self, registration_number: str, mileage: float):
        self.__registration_number: str = ""
        self.__mileage: float = 0.0
        self.registration_number = registration_number
        self.mileage = mileage

    @property
    def registration_number(self) -> str:
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value: str) -> None:
        value = value.strip().upper()
        if not value:
            raise ValueError("Registration number cannot be blank.")
        self.__registration_number = value

    @property
    def mileage(self) -> float:
        return self.__mileage

    @mileage.setter
    def mileage(self, value: float) -> None:
        if value < 0:
            raise ValueError("Mileage cannot be negative.")
        self.__mileage = value

    @property
    @abstractmethod
    def vehicle_type(self) -> VehicleType:
        pass

    @abstractmethod
    def daily_rate(self) -> float:
        pass

    @abstractmethod
    def late_fee(self, days: int) -> float:
        pass

class Car(Vehicle):
    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.CAR

    def daily_rate(self) -> float:
        return 2500.0

    def late_fee(self, days: int) -> float:
        return max(days, 0) * 500.0

class Bike(Vehicle):
    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.BIKE

    def daily_rate(self) -> float:
        return 800.0

    def late_fee(self, days: int) -> float:
        return max(days, 0) * 150.0

class Van(Vehicle):
    @property
    def vehicle_type(self) -> VehicleType:
        return VehicleType.VAN

    def daily_rate(self) -> float:
        return 4000.0

    def late_fee(self, days: int) -> float:
        return max(days, 0) * 750.0

class Customer:
    def __init__(self, customer_id: str, name: str):
        self.customer_id = customer_id
        self.name = name

class Rental:
    # Composition / HAS-A: rental contains references to its vehicle and customer.
    def __init__(self, vehicle: Vehicle, customer: Customer, days: int, late_days: int = 0):
        if days <= 0:
            raise ValueError("Rental duration must be at least one day.")
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days

    def amount(self) -> float:
        return self.vehicle.daily_rate() * self.days + self.vehicle.late_fee(self.late_days)

def main() -> None:
    customers = [
        Customer("C01", "Anu"), Customer("C02", "Bala"),
        Customer("C03", "Chitra"), Customer("C04", "Deepak"),
    ]
    rentals: list[Rental] = [
        Rental(Car("TN01AB1234", 18000), customers[0], 3, 1),
        Rental(Bike("TN02CD2345", 9200), customers[1], 2, 0),
        Rental(Van("TN03EF3456", 41000), customers[2], 4, 2),
        Rental(Car("TN04GH4567", 22000), customers[3], 1, 0),
    ]
    print("VEHICLE RENTAL INVOICE REPORT")
    total_revenue: float = 0.0
    # One loop handles all concrete vehicle types.
    for rental in rentals:
        amount = rental.amount()
        total_revenue += amount
        print(f"{rental.vehicle.vehicle_type.value:<5} {rental.vehicle.registration_number:<12} "
              f"{rental.customer.name:<8} {rental.days:>2} days + {rental.late_days} late "
              f"₹{amount:,.2f}")
    print(f"Total revenue: ₹{total_revenue:,.2f}")

    # Demonstrate property validation.
    try:
        Car("", 100)
    except ValueError as error:
        print(f"Validation test: {error}")
    try:
        Bike("TN05JK5678", -10)
    except ValueError as error:
        print(f"Validation test: {error}")

if __name__ == "__main__":
    main()

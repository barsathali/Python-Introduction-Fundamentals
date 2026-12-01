# Class Diagram – Vehicle Rental

```mermaid
classDiagram
    class Vehicle {
        <<abstract>>
        -registration_number: str
        -mileage: float
        +daily_rate()* float
        +late_fee(days)* float
    }
    Vehicle <|-- Car
    Vehicle <|-- Bike
    Vehicle <|-- Van
    class Rental {
        +vehicle: Vehicle
        +customer: Customer
        +days: int
        +amount() float
    }
    Rental --> Vehicle : has-a
    Rental --> Customer : has-a
    class Customer {
        +customer_id: str
        +name: str
    }
    class VehicleType {
        <<enumeration>>
        CAR
        BIKE
        VAN
    }
    Vehicle --> VehicleType
```

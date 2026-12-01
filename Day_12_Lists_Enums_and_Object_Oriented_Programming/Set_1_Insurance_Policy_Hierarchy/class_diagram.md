# Class Diagram – Insurance Policy Hierarchy

```mermaid
classDiagram
    class Policy {
        <<abstract>>
        -policy_number: str
        +policy_number: property
        +holder: str
        +status: PolicyStatus
        +calculate_premium()* float
    }
    class PolicyStatus {
        <<enumeration>>
        DRAFT
        ACTIVE
        LAPSED
        CANCELLED
    }
    Policy <|-- MotorPolicy
    Policy <|-- HealthPolicy
    Policy <|-- TravelPolicy
    Policy <|-- HomePolicy
    Policy --> PolicyStatus
```

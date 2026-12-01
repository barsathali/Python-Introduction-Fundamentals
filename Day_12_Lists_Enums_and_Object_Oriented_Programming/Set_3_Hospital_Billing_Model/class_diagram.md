# Class Diagram – Hospital Billing

```mermaid
classDiagram
    class Visit {
        <<abstract>>
        +patient_identifier: property
        +calculate_bill()* float
    }
    Visit <|-- OutPatientVisit
    Visit <|-- InPatientVisit
    Visit <|-- EmergencyVisit
    class Patient {
        +patient_id: str
        +name: str
    }
    class Doctor {
        +doctor_id: str
        +name: str
        +department: str
    }
    Visit --> Patient : has-a
    Visit --> Doctor : has-a
    Visit --> VisitType
    class VisitType {
        <<enumeration>>
        OUTPATIENT
        INPATIENT
        EMERGENCY
    }
```

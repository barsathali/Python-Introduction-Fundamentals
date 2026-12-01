from abc import ABC, abstractmethod
from enum import Enum

class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"

class Patient:
    def __init__(self, patient_id: str, name: str):
        self.patient_id = patient_id
        self.name = name

class Doctor:
    def __init__(self, doctor_id: str, name: str, department: str):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department

class Visit(ABC):
    def __init__(self, patient: Patient, doctor: Doctor, visit_id: str):
        self.patient = patient
        self.doctor = doctor
        self.visit_id = visit_id

    @property
    def patient_identifier(self) -> str:
        return self.patient.patient_id

    @abstractmethod
    def calculate_bill(self) -> float:
        pass

    @property
    @abstractmethod
    def visit_type(self) -> VisitType:
        pass

class OutPatientVisit(Visit):
    def __init__(self, patient: Patient, doctor: Doctor, visit_id: str, consultation_fee: float, lab_fee: float = 0):
        super().__init__(patient, doctor, visit_id)
        self.consultation_fee = consultation_fee
        self.lab_fee = lab_fee

    @property
    def visit_type(self) -> VisitType:
        return VisitType.OUTPATIENT

    def calculate_bill(self) -> float:
        return self.consultation_fee + self.lab_fee

class InPatientVisit(Visit):
    def __init__(self, patient: Patient, doctor: Doctor, visit_id: str, days: int, daily_charge: float, treatment_fee: float):
        super().__init__(patient, doctor, visit_id)
        self.days = days
        self.daily_charge = daily_charge
        self.treatment_fee = treatment_fee

    @property
    def visit_type(self) -> VisitType:
        return VisitType.INPATIENT

    def calculate_bill(self) -> float:
        return self.days * self.daily_charge + self.treatment_fee

class EmergencyVisit(Visit):
    def __init__(self, patient: Patient, doctor: Doctor, visit_id: str, base_fee: float, surcharge: float):
        super().__init__(patient, doctor, visit_id)
        self.base_fee = base_fee
        self.surcharge = surcharge

    @property
    def visit_type(self) -> VisitType:
        return VisitType.EMERGENCY

    def calculate_bill(self) -> float:
        return self.base_fee + self.surcharge

def main() -> None:
    patients = [
        Patient("P001", "Asha"), Patient("P002", "Bala"),
        Patient("P003", "Charan"), Patient("P004", "Divya"),
    ]
    doctors = [
        Doctor("D01", "Dr. Kumar", "Cardiology"),
        Doctor("D02", "Dr. Meena", "Orthopaedics"),
        Doctor("D03", "Dr. Ravi", "Emergency"),
        Doctor("D04", "Dr. Nila", "Cardiology"),
    ]
    visits: list[Visit] = [
        OutPatientVisit(patients[0], doctors[0], "V001", 700, 300),
        InPatientVisit(patients[1], doctors[1], "V002", 3, 2500, 6000),
        EmergencyVisit(patients[2], doctors[2], "V003", 1500, 2000),
        OutPatientVisit(patients[3], doctors[3], "V004", 800, 0),
    ]
    print("HOSPITAL VISIT BILL SUMMARY")
    total: float = 0.0
    department_totals: dict[str, float] = {}
    for visit in visits:
        amount = visit.calculate_bill()
        total += amount
        department = visit.doctor.department
        department_totals[department] = department_totals.get(department, 0.0) + amount
        print(f"{visit.visit_id:<5} {visit.patient.name:<8} {visit.patient_identifier:<5} "
              f"{visit.visit_type.value:<12} {department:<14} ₹{amount:,.2f}")
    print(f"Grand total: ₹{total:,.2f}")
    for department, amount in department_totals.items():
        print(f"{department}: ₹{amount:,.2f}")

    # Nested list: department rows × months columns (sample billed totals).
    monthly_department_totals: list[list[float]] = [
        [12000, 15000, 13500],  # Cardiology
        [18000, 17500, 19000],  # Orthopaedics
        [9000, 11000, 10500],   # Emergency
    ]
    department_names = ["Cardiology", "Orthopaedics", "Emergency"]
    month_names = ["Jan", "Feb", "Mar"]
    print("\\nDepartment × Month totals")
    for row_index, row in enumerate(monthly_department_totals):
        print(f"{department_names[row_index]} row total: ₹{sum(row):,.2f}")
    for column_index, month in enumerate(month_names):
        column_total = sum(row[column_index] for row in monthly_department_totals)
        print(f"{month} column total: ₹{column_total:,.2f}")

    print("\\nDesign note: Patient should not inherit from Visit. A visit HAS-A Patient and Doctor; composition models this relationship.")

if __name__ == "__main__":
    main()

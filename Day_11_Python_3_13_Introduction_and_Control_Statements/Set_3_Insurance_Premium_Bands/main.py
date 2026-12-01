import csv
from pathlib import Path

DATA = Path(__file__).with_name("applicants.csv")

def bmi_details(height: float, weight: float) -> tuple[float, str, float]:
    if height <= 0 or weight <= 0: raise ValueError("Height and weight must be positive.")
    bmi: float = weight / (height * height)
    if bmi < 18.5: return bmi, "underweight", 0.02
    elif bmi < 25: return bmi, "normal", 0.00
    elif bmi < 30: return bmi, "overweight", 0.10
    else: return bmi, "obese", 0.20

def base_premium(age: int, term: int) -> float:
    match age:
        case x if 18 <= x <= 30: age_base = 5000.0
        case x if 31 <= x <= 45: age_base = 7000.0
        case x if 46 <= x <= 60: age_base = 9500.0
        case x if 61 <= x <= 65: age_base = 12000.0
        case _: return 0.0
    match term:
        case x if x <= 5: factor = 0.90
        case x if x <= 10: factor = 1.00
        case x if x <= 15: factor = 1.10
        case x if x <= 20: factor = 1.20
        case _: factor = 1.30
    return age_base * factor

def assess(a: dict[str, str]) -> dict[str, object]:
    age: int = int(a["age"])
    height: float = float(a["height_m"])
    weight: float = float(a["weight_kg"])
    term: int = int(a["policy_years"])
    smoker: bool = a["smoker"].strip().lower() == "yes"
    bmi, band, bmi_loading = bmi_details(height, weight)
    eligible: bool = 18 <= age <= 65 and 5 <= term <= 30
    base: float = base_premium(age, term)
    smoker_loading: float = 0.25 if smoker else 0.0
    # Multiplication is performed before addition; parentheses group the loading percentages.
    final: float = base * (1 + bmi_loading + smoker_loading) if eligible else 0.0
    return {"bmi": bmi, "band": band, "base": base, "final": final, "eligible": eligible}

def main() -> None:
    with DATA.open(newline="", encoding="utf-8") as f:
        applicants: list[dict[str, str]] = list(csv.DictReader(f))
    print("DAY 11 - SET 3: INSURANCE PREMIUM BANDS")
    print(f"{'ID':<7}{'NAME':<10}{'BMI':>7}{'BMI BAND':<14}{'BASE':>11}{'FINAL':>12}{'STATUS':>12}")
    for a in applicants:
        try:
            r: dict[str, object] = assess(a)
        except (ValueError, KeyError) as error:
            print(f"{a.get('applicant_id', 'UNKNOWN')}: invalid record: {error}")
            break
        status: str = "ELIGIBLE" if r["eligible"] else "INELIGIBLE"
        print(f"{a['applicant_id']:<7}{a['name']:<10}{r['bmi']:>7.1f}{r['band']:<14}"
              f"{r['base']:>11.2f}{r['final']:>12.2f}{status:>12}")
    else:
        print("Batch validation complete: all eight records were processed.")
    print("\\nType conversion examples")
    for raw in ["42", "forty", ""]:
        try:
            value: int = int(raw)
            print(f"int({raw!r}) -> {value}")
        except ValueError as error:
            print(f"int({raw!r}) raises ValueError: {error}")

if __name__ == "__main__":
    main()

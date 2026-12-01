import csv
from pathlib import Path

DATA = Path(__file__).with_name("applicants.csv")
DAILY_APPROVAL_LIMIT: int = 3

def credit_product(score: int) -> tuple[str, float]:
    match score:
        case x if x >= 800: return "Premium Personal Loan", 8.5
        case x if x >= 740: return "Preferred Personal Loan", 10.0
        case x if x >= 680: return "Standard Personal Loan", 12.5
        case x if x >= 600: return "Secured Review Loan", 15.0
        case _: return "Not eligible", 0.0

def evaluate(a: dict[str, str]) -> dict[str, object]:
    age: int = int(a["age"])
    income: float = float(a["monthly_income"])
    emi: float = float(a["monthly_emi"])
    score: int = int(a["credit_score"])
    employment: str = a["employment_type"].strip().lower()
    loans: int = int(a["existing_loans"])
    reasons: list[str] = []

    if age < 0: reasons.append("negative age")
    elif age < 21 or age > 60: reasons.append("age must be 21–60")
    if income <= 0:
        ratio: float = 1.0
        reasons.append("income must be greater than zero")
    else:
        ratio = emi / income
        if ratio > 0.50: reasons.append("EMI-to-income ratio exceeds 50%")
    if not 300 <= score <= 900: reasons.append("credit score out of range")
    elif score < 600: reasons.append("credit score below 600")
    if employment not in ("salaried", "self_employed"): reasons.append("unsupported employment type")
    if loans > 3: reasons.append("existing-loan count exceeds 3")

    product, rate = credit_product(score) if 300 <= score <= 900 else ("Not eligible", 0.0)
    return {"approved": not reasons, "ratio": ratio, "product": product, "rate": rate, "reasons": reasons}

def main() -> None:
    with DATA.open(newline="", encoding="utf-8") as f:
        applicants: list[dict[str, str]] = list(csv.DictReader(f))
    print(f"{'ID':<7}{'NAME':<12}{'DECISION':<12}{'EMI/INCOME':>12}{'PRODUCT':<28}{'RATE':>8}")
    approved: int = 0
    for a in applicants:
        try:
            result: dict[str, object] = evaluate(a)
        except (ValueError, KeyError) as error:
            print(f"{a.get('applicant_id', 'UNKNOWN'):<7} Invalid record: {error}")
            continue
        if result["approved"]:
            if approved >= DAILY_APPROVAL_LIMIT:
                print(f"Daily approval limit ({DAILY_APPROVAL_LIMIT}) reached; remaining records deferred.")
                break
            approved += 1
        decision: str = "APPROVED" if result["approved"] else "REJECTED"
        print(f"{a['applicant_id']:<7}{a['name']:<12}{decision:<12}{result['ratio']:>11.1%} "
              f"{result['product']:<28}{result['rate']:>7.1f}%")
        if result["reasons"]: print(f"       Reasons: {', '.join(result['reasons'])}")
    else:
        print(f"Loop else: all {len(applicants)} records processed.")
    print(f"Approved within daily limit: {approved}")
    for age, income, score in [(-1, 50000, 700), (30, 0, 700), (30, 50000, 950)]:
        edge = {"age": str(age), "monthly_income": str(income), "monthly_emi": "1000",
                "credit_score": str(score), "employment_type": "salaried", "existing_loans": "0"}
        print(f"Edge case age={age}, income={income}, score={score}: {evaluate(edge)['reasons']}")

if __name__ == "__main__":
    main()

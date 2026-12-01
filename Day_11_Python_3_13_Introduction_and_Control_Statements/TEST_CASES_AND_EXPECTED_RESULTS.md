# Test cases and expected behaviour

## Set 1 – Loan Eligibility
- L001 approved.
- L003 rejected: age below 21.
- L004 rejected: zero income.
- L007 rejected: EMI ratio exceeds 50% and unsupported employment.
- L009 rejected: negative age.
- Jaya/L010 rejected: score exceeds 900.

## Set 2 – Utility Billing
| Units | Expected energy charge |
|---:|---:|
| 100 | ₹300.00 |
| 101 | ₹304.50 |
| 200 | ₹750.00 |
| 201 | ₹756.00 |
| 400 | ₹1,950.00 |
| 401 | ₹1,957.50 |

## Set 3 – Insurance
BMI below 18.5 underweight; 18.5–24.9 normal; 25–29.9 overweight; 30+ obese. Age outside 18–65 is ineligible. `int("42")` succeeds; `int("forty")` and `int("")` raise `ValueError`.

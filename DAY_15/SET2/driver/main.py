from functools import reduce


# Task 1: Callable class using __call__
class DiscountRule:
    def __init__(self, name, percentage):
        self.name = name
        self.percentage = percentage

    def __call__(self, fee):
        return fee - (fee * self.percentage / 100)


early_bird = DiscountRule("Early Bird", 10)
sibling = DiscountRule("Sibling", 5)
scholarship = DiscountRule("Scholarship", 15)

fee = 50000
print("TASK 1: INDIVIDUAL DISCOUNTS")
print(early_bird(fee))
print(sibling(fee))
print(scholarship(fee))


# Task 2: Chain discounts using reduce
discounts = [early_bird, sibling, scholarship]
final_fee = reduce(lambda current_fee, rule: rule(current_fee), discounts, fee)

print("\nTASK 2: DISCOUNT CHAIN")
current_fee = fee
for rule in discounts:
    current_fee = rule(current_fee)
    print(rule.name, "->", current_fee)
print("Final Fee:", final_fee)


# Task 3: Procedural function and functional refactoring
def process_fees_procedural(fees):
    eligible_fees = []
    final_fees = []
    for amount in fees:
        if amount >= 30000:
            eligible_fees.append(amount)
    for amount in eligible_fees:
        discount = amount * 0.10
        final_fees.append(amount - discount)
    return final_fees


fees = [20000, 35000, 50000, 25000, 40000]
eligible_fees = [amount for amount in fees if amount >= 30000]
apply_discount = lambda amount: amount * 0.90
final_fees = [apply_discount(amount) for amount in eligible_fees]
filtered_fees = list(filter(lambda amount: amount >= 30000, fees))
mapped_fees = list(map(lambda amount: amount * 0.90, filtered_fees))

print("\nTASK 3: PROCEDURAL VS FUNCTIONAL")
print("Procedural:", process_fees_procedural(fees))
print("Comprehension:", final_fees)
print("Filter and Map:", mapped_fees)


# Task 4: Bound method with sorted
class Student:
    def __init__(self, name, fee):
        self.name = name
        self.fee = fee

    def get_fee(self):
        return self.fee


students = [
    Student("Asha", 40000),
    Student("Ravi", 30000),
    Student("Kiran", 50000),
]
sorted_students = sorted(students, key=Student.get_fee)

print("\nTASK 4: SORTED STUDENTS")
for student in sorted_students:
    print(student.name, student.fee)


# Constructor reference with map
class FeeRecord:
    def __init__(self, amount):
        self.amount = amount


fee_values = [20000, 30000, 40000]
records = list(map(FeeRecord, fee_values))

print("\nCONSTRUCTOR REFERENCE")
for record in records:
    print(record.amount)


# Task 5: Dictionary dispatch table
def calculate_discount(fee):
    return fee * 0.10


def calculate_scholarship(fee):
    return fee * 0.20


def calculate_final_fee(fee):
    return fee


operations = {
    "discount": calculate_discount,
    "scholarship": calculate_scholarship,
    "final": calculate_final_fee,
}

choice = "scholarship"
result = operations[choice](50000)
print("\nDISPATCH TABLE")
print("Result:", result)


# Late-binding problem and fixes
discount_rates = [10, 15, 20]
wrong_functions = []
for rate in discount_rates:
    wrong_functions.append(lambda amount: amount * rate / 100)

print("\nTASK 5: LATE-BINDING PROBLEM")
for calculate in wrong_functions:
    print(calculate(50000))


# Fix 1: Capture the current value using a default argument
correct_functions = []
for rate in discount_rates:
    correct_functions.append(
        lambda amount, rate=rate: amount * rate / 100
    )

print("\nFIX 1: DEFAULT ARGUMENT")
for calculate in correct_functions:
    print(calculate(50000))


# Fix 2: Capture the current value in a closure
def create_discount(rate):
    def calculate(amount):
        return amount * rate / 100
    return calculate


closure_functions = [create_discount(rate) for rate in discount_rates]

print("\nFIX 2: CLOSURE")
for calculate in closure_functions:
    print(calculate(50000))


# Unit-test-style assertions
assert early_bird(50000) == 45000
assert sibling(50000) == 47500
assert scholarship(50000) == 42500
assert final_fee == 36337.5
assert process_fees_procedural(fees) == [31500.0, 45000.0, 36000.0]
assert [student.fee for student in sorted_students] == [30000, 40000, 50000]
assert [record.amount for record in records] == [20000, 30000, 40000]
assert operations["scholarship"](50000) == 10000
assert [calculate(50000) for calculate in correct_functions] == [5000, 7500, 10000]
assert [calculate(50000) for calculate in closure_functions] == [5000, 7500, 10000]

print("\nAll test assertions passed!")

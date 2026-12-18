# Day 16 – Assignment Documentation

## SET1 – Payment File Ingestion

**Scenario:** Process a payment CSV file, validate every record, separate successful payments from failures, and generate an audit trail and summary report.

**Implementation details**
1. Defines a custom exception hierarchy: `PaymentError`, `ValidationError`, `ReconciliationError`, and `InvalidAmountError`.
2. Uses an `AuditLog` context manager to write processing start/end events and row-level outcomes.
3. Generates a reproducible 200-row payment CSV with deliberate invalid examples.
4. Validates required fields and positive numeric amounts; detects duplicate payment IDs.
5. Handles specific exceptions before their parent classes.
6. Writes valid records to `valid_payments.csv` and detailed failures/aggregates to `payment_error_summary.txt`.
7. Uses `Counter` to summarize failure types and computes totals by payment mode.
8. Uses `map` and `reduce` to calculate payable amounts, total payable, and the highest payable order.
9. Uses `functools.partial` for state tax calculators, a guard clause for discount calculation, and the walrus operator for order lookup.

**Verified run:** 200 input rows; 196 successful payments; 4 failed payments (2 invalid amounts, 1 missing payment ID, and 1 duplicate payment ID).

## SET2 – Server Log Analytics

**Scenario:** Parse a large server log, skip malformed records, analyze errors by hour and service, and compare two filtering approaches.

**Implementation details**
1. Generates 100,000 pipe-delimited log records and includes malformed records to exercise error handling.
2. Implements `read_logs()` as a generator so records can be parsed iteratively.
3. Uses `datetime` and `timedelta` to create timestamps and normalize records to hourly groups.
4. Uses `groupby`, `chain`, and `islice` from `itertools` for grouped analysis and limited output.
5. Uses `defaultdict` for service-wise records and error counts.
6. Calculates average response time and maximum response time.
7. Compares list comprehension and explicit-loop filtering using `perf_counter` and `tracemalloc`.

**Verified run:** 99,999 valid records are parsed; malformed lines are reported and skipped. The comprehension and loop produce the same set of error records. Runtime and memory measurements vary by machine.

## SET3 – Sales Analytics

**Scenario:** Combine customer, product, order and order-item information, reject invalid source rows, calculate sales metrics, and reconcile Python aggregates with reference SQL aggregates.

**Implementation details**
1. Creates lookup dictionaries for customers, products, and orders to join each order item.
2. Defines `DataQualityError` and validates missing/negative prices and invalid quantities.
3. Uses `Counter` and `defaultdict` for category revenue, customer spending, order totals, repeat customers, and regional grouping.
4. Calculates top customers, high-/low-value orders, month-wise sales, and average basket value.
5. Compares Python results with the SQL reference aggregates shown in the assignment material and writes `reconciliation_report.txt`.
6. Compares list-comprehension and explicit-loop filtering for high-value sales.

**Verified run:** 8 valid sales records and 2 rejected test records. Category revenue, monthly sales, and customer spending match the reference SQL aggregates.

## Execution

Run from the `DAY_16` folder:

```bash
python3 SET1/driver/main.py
python3 SET2/driver/main.py
python3 SET3/driver/main.py
```

Python 3.10+ is recommended. All three scripts use only the Python standard library.

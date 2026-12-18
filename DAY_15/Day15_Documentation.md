# Day 15 – Assignment Documentation

## Set 1 – Order Validation Rules
Implements independent order-validation functions and combines them into reusable predicates. Valid orders are filtered, payable values are calculated with `map`, and totals/highest values are aggregated with `reduce`. State-specific tax functions are created with `functools.partial`. The final section demonstrates guard clauses, safe `None` checks and assignment expressions.

## Set 2 – Fee and Discount Engine
Implements discount rules as callable objects and chains them using `reduce`. It compares procedural processing with comprehensions and `filter`/`map`, sorts students using a bound method, maps values through a constructor reference, and selects fee operations through a dictionary dispatch table. It demonstrates the late-binding closure issue and two fixes, then validates behavior with assertions.

## Set 3 – Invoice Due-Date and Time-Zone Calculator
Calculates invoice due dates and overdue days, converts UTC timestamps to India and New York time, distinguishes naive from timezone-aware datetimes, finds the next working day while skipping weekends and holidays, safely searches invoices, and sorts overdue invoice dictionaries by overdue days and amount.

## Execution
Use Python 3.10+ and run the `main.py` file in each set's `driver` directory. All required modules are from the Python standard library.

# Day 15 – Functional Programming, Callables and Date-Time Handling

## Topics
- **Set 1 – Order Validation Rules:** validation callables, combining predicates with `and_`/`or_`/negation, `filter`, `map`, `reduce`, `functools.partial`, guard clauses, `None` handling and the walrus operator.
- **Set 2 – Fee and Discount Engine:** callable classes (`__call__`), chained discounts with `reduce`, procedural and functional refactoring, comprehensions, `filter`/`map`, bound methods, constructor references, dictionary dispatch, late binding, default-argument capture, closures and assertions.
- **Set 3 – Invoice Due-Date and Time-Zone Calculator:** date arithmetic, overdue-day calculation, aware and naive datetimes, UTC conversion with `zoneinfo`, working-day calculation with holidays, safe invoice lookup and sorting with `sorted`/`lambda`.

## Run
From this folder, execute each set:

```bash
python3 SET1/driver/main.py
python3 SET2/driver/main.py
python3 SET3/driver/main.py
```

All solutions use Python's standard library. No third-party packages are required.

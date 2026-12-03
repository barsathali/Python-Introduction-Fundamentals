# Set 1 – Support Ticket Queue

- The 30 records are generated in `make_tickets()` so the test data is repeatable.
- A normalized `(user, summary)` tuple is the duplicate identity. Sorting by creation time before `setdefault` retains the earliest ticket.
- The key function sorts priority descending, then creation time and ticket number. `attrgetter` is used to sort by creation attributes when selecting the earliest duplicate.
- `heapq` is a min-heap, so priority is negated. Timestamp and ticket number provide deterministic tie-breaking.
- `Counter` reports category counts; `defaultdict(int)` reports user counts.
- `UnresolvedTicketIterator` implements `__iter__` and `__next__`.

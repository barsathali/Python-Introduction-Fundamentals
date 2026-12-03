# Day 14 – Test Coverage

## Set 1 – Support Ticket Queue
- Generates exactly 30 tickets.
- Duplicate `(user, summary)` pairs retain the earliest creation time.
- Sorts priority descending, creation time ascending, ticket number ascending.
- Heap uses priority, creation time and ticket number as tie-breakers.
- Uses `Counter` for category totals and `defaultdict` for user totals.
- Custom iterator returns only unresolved tickets and raises `StopIteration`.

## Set 2 – Retail Inventory Manager
- Dictionary keyed by SKU supports add, update, remove and low-stock listing.
- Tuple-key ordering: category ascending, quantity descending, name ascending.
- `total_ordering` supplies Product comparison methods.
- `deque(maxlen=10)` retains the latest ten movements.
- Generic repository stores Product and Supplier.
- Integer example distinguishes `==` from `is`.

## Set 3 – Course Waitlist
- Heap promotes senior learners first, then earlier registrations.
- Set removes duplicate learner/course registrations and reports count.
- Roster sorted by course, score descending, name.
- `total_ordering` demonstrates comparator-style ordering.
- Generator lazily yields one learner batch at a time.
- `frozenset` and set difference check prerequisites.

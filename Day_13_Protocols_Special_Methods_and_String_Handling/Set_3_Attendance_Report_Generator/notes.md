# Set 3 notes

- Learner equality/hash use normalized learner ID; Course equality/hash use normalized course code. Equal objects must have equal hashes to work as dictionary keys.
- `center`, `ljust`, `rjust` and f-string format specifications create fixed-width columns and percentage formatting.
- The supplied example `L101/Asha2024-03-01P` has no delimiter between name and date. This parser follows that compact pattern: after `/`, the final 11 characters are `YYYY-MM-DD` and status; the preceding characters are the learner name.
- `AttendanceRecord` is frozen; normal field assignment raises an exception.
- `@staticmethod` validates the learner ID; `@classmethod` creates a Learner from a dictionary.
- Dunder methods are special methods used by Python operations: `__eq__` equality, `__hash__` hashing, `__str__` readable display and `__repr__` developer representation.
- Strings are immutable; cleaning methods return new strings.

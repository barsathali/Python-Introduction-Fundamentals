# Set 1 notes

- `__eq__` defines value equality using normalized email. `__hash__` uses the same field. If `a == b`, then `hash(a) == hash(b)` must hold; this allows a set to remove duplicate email values.
- Do not mutate hash-relevant fields while an object is in a set or used as a dictionary key.
- A frozen dataclass provides generated value equality/hash and blocks normal field assignment. `NamedTuple` is immutable, tuple-like, indexable and unpackable.
- `sys.getsizeof` gives shallow, interpreter-dependent sizes; it does not include all referenced objects or the separate `__dict__` contents.
- Strings are immutable. `strip`, `casefold`, `split` and `replace` return new values. Use `==`, not `is`, for string value comparison; interning is an implementation optimization.
- `Protocol` is structural: notifier classes need only implement `send`, with no inheritance.
- `@classmethod` receives `cls` and supports alternative constructors. `@staticmethod` receives no implicit first argument and suits validation helpers.

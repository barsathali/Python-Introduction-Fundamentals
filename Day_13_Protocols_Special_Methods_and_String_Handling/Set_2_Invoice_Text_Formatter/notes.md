# Set 2 notes

- Repeated `+=` can create repeated intermediate strings. `''.join(parts)` is usually efficient when pieces are already available; `io.StringIO` supports incremental writes.
- The script compares identical 1,000-line data and asserts all results match. Timings depend on the machine, Python build and run.
- F-strings support alignment, width, thousands separators, precision and currency symbols. The invoice uses a triple-quoted template.
- `str(obj)` calls `__str__` for readable output; `repr(obj)` calls `__repr__` for developer-facing output. Use `!r` in f-strings for repr.
- `typing.Final` is a static type-checking instruction, not runtime enforcement. The separate demo intentionally reassigns the constant so a type checker can flag it.
- `Protocol` is structural: unrelated classes satisfy `Printable` by implementing `to_text`.

# Set 2 – Retail Inventory Manager

- `dict` keyed by SKU gives direct product lookup and supports add, update, remove and low-stock listing.
- The tuple sort key is `(category, -quantity, name)`.
- `Product` uses `functools.total_ordering`; equality and less-than compare SKU, and the decorator supplies the other rich comparisons.
- `deque(maxlen=10)` automatically retains only the ten latest stock movements.
- `Repository[T]` uses `TypeVar`, `Generic` and type annotations to store Product and Supplier.
- `==` compares values; `is` compares object identity. Integer caching is implementation-dependent, so use `==` for numeric comparisons.
- Sample stock quantities and reorder levels are illustrative because the brief does not provide values.

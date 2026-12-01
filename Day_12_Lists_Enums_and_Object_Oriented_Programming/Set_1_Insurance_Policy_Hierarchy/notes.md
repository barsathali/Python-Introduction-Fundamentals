# Set 1 Notes

- `PolicyStatus` enum keeps status values consistent.
- `Policy` is abstract and requires `calculate_premium()`.
- `policy_number` is encapsulated through a property setter which rejects blank IDs.
- Motor, Health, Travel and Home implement their own premium formula.
- One list and one loop demonstrate runtime polymorphism.
- HomePolicy is added without editing existing policy classes: Open/Closed Principle.
- A nested list represents region × month collections; row totals and column totals are calculated.
- Rates/formulas are example assumptions, not supplied assignment values.

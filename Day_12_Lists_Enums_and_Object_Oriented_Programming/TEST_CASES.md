# Validation / Test Notes

- Policy ID property rejects blank values.
- Each concrete policy class implements premium calculation; list loop handles mixed policies.
- Home policy added as a new subclass without changing existing ones.
- Vehicle registration is normalized to uppercase and rejects blank values; mileage rejects negatives.
- Rental duration must be positive.
- Rental revenue includes daily-rate × rental-days plus late fee.
- Visit subclasses all expose the same bill interface.
- Visit patient ID is read-only through `patient_identifier`.
- Nested-list totals are printed by row and column.
- The sample business values are illustrative; the assignment does not supply rates.

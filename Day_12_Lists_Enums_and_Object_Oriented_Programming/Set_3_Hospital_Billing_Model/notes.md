# Set 3 Notes

VisitType enum identifies visit categories. Abstract Visit defines `calculate_bill()`. Outpatient combines consultation and lab fees, inpatient uses per-day charge plus treatment fee, and emergency adds a surcharge. Patient identifier is a read-only property. Visits compose Patient and Doctor objects, and a single polymorphic loop prints invoice summaries and accumulates department totals. The nested list demonstrates department × month totals.

Wrong inheritance example: making Patient a subclass of Visit is incorrect because a patient is not a visit. A Visit HAS-A Patient and Doctor, so composition is the appropriate model.

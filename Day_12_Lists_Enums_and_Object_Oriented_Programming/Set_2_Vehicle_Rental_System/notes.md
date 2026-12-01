# Set 2 Notes

Vehicle is an abstract base class. Car, Bike and Van override daily rate and late-fee calculations. Registration and mileage use double-underscore attributes with property validation. Rental HAS-A Vehicle and Customer; this is composition/association rather than inheritance because a rental is not a vehicle or a customer. A single rentals loop calculates revenue for all vehicle types.

God-class refactor: separate vehicle/rate responsibilities into Vehicle subclasses, customer information into Customer, rental duration and amount into Rental, and report display into the main/reporting layer. This follows Single Responsibility Principle.

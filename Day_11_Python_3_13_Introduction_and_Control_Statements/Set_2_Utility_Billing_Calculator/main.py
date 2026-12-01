import sys

def energy_charge(units: float) -> float:
    if units < 0: raise ValueError("Consumption cannot be negative.")
    if units <= 100: return units * 3.0
    elif units <= 200: return 300 + (units - 100) * 4.5
    elif units <= 400: return 750 + (units - 200) * 6.0
    else: return 1950 + (units - 400) * 7.5

def fixed_charge(category: str) -> float:
    match category.lower():
        case "domestic": return 50.0
        case "commercial": return 150.0
        case "industrial": return 500.0
        case _: raise ValueError("Choose domestic, commercial or industrial.")

def bill(units: float, category: str, late: bool, online: bool) -> dict[str, float]:
    energy: float = energy_charge(units)
    subtotal: float = energy + fixed_charge(category)
    # Parentheses make the order explicit: add surcharge to subtotal, then subtract rebate.
    surcharge: float = subtotal * 0.05 if late else 0.0
    rebate: float = subtotal * 0.02 if online else 0.0
    return {"units": units, "energy": energy, "subtotal": subtotal,
            "surcharge": surcharge, "rebate": rebate, "total": subtotal + surcharge - rebate}

def show(label: str, result: dict[str, float]) -> None:
    print(f"{label:<14} Units {result['units']:>6.1f} | Energy ₹{result['energy']:>8.2f} | "
          f"Subtotal ₹{result['subtotal']:>8.2f} | Surcharge ₹{result['surcharge']:>7.2f} | "
          f"Rebate ₹{result['rebate']:>7.2f} | Total ₹{result['total']:>8.2f}")

def twelve_month_statement() -> None:
    readings: list[float] = [120, 98, 145, 201, 180, 220, 310, 275, 401, 390, 160, 110]
    print("\\n12-month statement")
    for month, units in enumerate(readings, start=1):
        print(f"Month {month:>2}: {units:>6.1f} units, energy charge ₹{energy_charge(units):.2f}")

def interactive() -> None:
    print("\\nEnter readings; q exits.")
    while True:
        raw: str = input("Units: ").strip()
        if raw.lower() == "q": break
        try:
            units: float = float(raw)
            show("Reading", bill(units, "domestic", False, False))
        except ValueError as error:
            print(f"Invalid reading: {error}")

def main() -> None:
    print("DAY 11 - SET 2: UTILITY BILLING CALCULATOR")
    for units in [100, 101, 200, 201, 400, 401]:
        show(f"{units:g} units", bill(units, "domestic", False, False))
    print("\\nConsumer category examples")
    for category in ["domestic", "commercial", "industrial"]:
        show(category, bill(250, category, True, True))
    twelve_month_statement()
    if "--interactive" in sys.argv: interactive()

if __name__ == "__main__":
    main()

"""
Substation Maintenance Schedule Helper
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Prints substation maintenance checklists by frequency so they can
be copied into a shift log or printed for the control room.
"""

CHECKLISTS = {
    "daily": [
        "Record hourly readings: voltage, current, MW/MVAR, frequency, PF",
        "Transformer oil level, oil/winding temperature, cooling running",
        "Breaker SF6 pressure, spring charged, operation counter",
        "Battery bank and charger healthy, DC voltage normal",
        "Relay flags/alarms checked and logged, SCADA healthy",
        "Yard inspection: leakage, bird nests, earthing intact",
    ],
    "weekly": [
        "Transformer breather silica gel colour check",
        "Battery electrolyte level and specific gravity of pilot cells",
        "DG set fuel, coolant and auto-start trial",
        "Control room air conditioning working",
        "Capacitor bank fuses and unbalance relay check",
    ],
    "monthly": [
        "Buchholz relay gas check, OLTC counter and oil level",
        "Breaker mechanism heaters and lubrication points",
        "Isolator/earth switch alignment and contact condition",
        "CT/PT oil level and terminal box condition",
        "Lightning arrester leakage current counter reading",
        "Earth pit watering and connection condition",
    ],
    "annual": [
        "Transformer IR, PI, bushing tan-delta, oil BDV and DGA",
        "Breaker contact resistance and timing tests",
        "CT/PT ratio, polarity and knee-point tests",
        "Relay calibration and end-to-end trip testing",
        "Earth grid resistance measurement and record update",
        "Fire protection system testing",
    ],
}


def print_checklist(frequency):
    """Print the checklist for the given frequency."""
    items = CHECKLISTS.get(frequency.lower())
    if items is None:
        print(f"Unknown frequency '{frequency}'. "
              f"Choose from: {', '.join(CHECKLISTS)}")
        return
    print(f"\n=== {frequency.upper()} SUBSTATION CHECKLIST ===")
    for i, item in enumerate(items, 1):
        print(f"  [ ] {i}. {item}")


def main():
    print("Substation Maintenance Schedule Helper")
    choice = input("Frequency (daily/weekly/monthly/annual/all) "
                   "[daily]: ").strip().lower() or "daily"
    if choice == "all":
        for frequency in CHECKLISTS:
            print_checklist(frequency)
    else:
        print_checklist(choice)


if __name__ == "__main__":
    main()

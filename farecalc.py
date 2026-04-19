RATES_PER_KM = {
    "Economy": 10,
    "Premium": 18,
    "SUV": 25,
}

SURGE_MULTIPLIER = 1.5
PEAK_START_HOUR = 17
PEAK_END_HOUR = 20


def calculate_fare(km, vehicle_type, hour):
    """Return the final fare based on distance, vehicle type, and hour."""
    normalized_type = vehicle_type.strip().lower()
    vehicle_lookup = {name.lower(): name for name in RATES_PER_KM}

    if normalized_type not in vehicle_lookup:
        raise ValueError("Service Not Available")

    selected_type = vehicle_lookup[normalized_type]
    base_fare = km * RATES_PER_KM[selected_type]
    if PEAK_START_HOUR <= hour <= PEAK_END_HOUR:
        return base_fare * SURGE_MULTIPLIER
    return base_fare


def main():
    print("=== CityCab Ride Estimate ===")

    try:
        km = float(input("Enter distance in km: ").strip())
        hour = int(input("Enter hour of day (0-23): ").strip())
        vehicle_type = input("Enter vehicle type (Economy/Premium/SUV): ").strip()

        if km < 0:
            print("Invalid distance. Please enter a non-negative value.")
            return

        if not 0 <= hour <= 23:
            print("Invalid hour. Please enter a value between 0 and 23.")
            return

        final_fare = calculate_fare(km, vehicle_type, hour)
        normalized_type = vehicle_type.lower()
        selected_type = next(
            (name for name in RATES_PER_KM if name.lower() == normalized_type),
            vehicle_type,
        )
        base_fare = km * RATES_PER_KM[selected_type]
        surge_applied = PEAK_START_HOUR <= hour <= PEAK_END_HOUR

        print("\n------ Price Receipt ------")
        print(f"Vehicle Type : {selected_type}")
        print(f"Distance     : {km:.2f} km")
        print(f"Rate/km      : {RATES_PER_KM[selected_type]:.2f}")
        print(f"Base Fare    : {base_fare:.2f}")
        print(
            f"Surge        : {'1.5x (Peak Hours)' if surge_applied else 'No Surge'}"
        )
        print(f"Final Fare   : {final_fare:.2f}")
        print("---------------------------")

    except ValueError as error:
        if str(error) == "Service Not Available":
            print("Service Not Available")
        else:
            print("Invalid input. Please enter numeric values for km and hour.")


if __name__ == "__main__":
    main()

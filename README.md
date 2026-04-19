# Fare Calculator (Python)

A simple command-line Python program that estimates a ride fare based on:

- Distance traveled (kilometers)
- Vehicle type (Economy, Premium, SUV)
- Time of day (with a peak-hour surge multiplier)

The repository contains a single script, `farecalc.py`, which can be used as a small example project for input validation, basic business rules, and console output formatting.

## Features

- Supports three vehicle categories:
  - Economy
  - Premium
  - SUV
- Per-kilometer pricing by vehicle type
- Peak-hour surge pricing
- Validates:
  - Non-negative distance
  - Hour range (0–23)
  - Vehicle type availability
- Prints a formatted receipt including base fare, surge status, and final fare

## Fare Rules

### Base rates (per km)

| Vehicle Type | Rate / km |
|------------:|----------:|
| Economy     | 10        |
| Premium     | 18        |
| SUV         | 25        |

### Surge pricing

- Surge multiplier: `1.5x`
- Peak hours: from `17` to `20` (inclusive)

If the ride hour is between `17` and `20`, the final fare is:

```
final_fare = base_fare * 1.5
```

Otherwise:

```
final_fare = base_fare
```

## Requirements

- Python 3.8+ (any modern Python 3 version should work)
- No external dependencies

## Project Structure

```
.
└── farecalc.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/imankush10/python-usecase.git
cd python-usecase
```

## Usage

Run the script:

```bash
python farecalc.py
```

You will be prompted to enter:

1. Distance in km (float)
2. Hour of day (0–23)
3. Vehicle type (Economy/Premium/SUV)

### Example (non-peak hour)

Input:
- Distance: `10`
- Hour: `14`
- Vehicle type: `Economy`

Expected behavior:
- Base fare = `10 km * 10 = 100`
- Surge = No
- Final fare = `100`

### Example (peak hour surge)

Input:
- Distance: `12.5`
- Hour: `18`
- Vehicle type: `Premium`

Expected behavior:
- Base fare = `12.5 km * 18 = 225`
- Surge = `1.5x`
- Final fare = `225 * 1.5 = 337.5`

## Using as a Module (Optional)

The core calculation logic is implemented in:

- `calculate_fare(km, vehicle_type, hour)`

Example:

```python
from farecalc import calculate_fare

fare = calculate_fare(10, "Economy", 14)
print(fare)
```

Notes:
- `vehicle_type` matching is case-insensitive and ignores surrounding whitespace.
- A `ValueError("Service Not Available")` is raised if an unsupported vehicle type is provided.

## Error Handling

The program prints user-friendly messages for common input errors, including:

- Negative distance
- Invalid hour (outside 0–23)
- Unsupported vehicle type
- Non-numeric distance/hour input

## Customization

To change pricing rules, update constants in `farecalc.py`:

- `RATES_PER_KM`
- `SURGE_MULTIPLIER`
- `PEAK_START_HOUR`
- `PEAK_END_HOUR`

#!/usr/bin/python3
def compute_ratios(values):
    """Divide each number by the minimum value in the list."""
    if not values:
        raise ValueError("Input list cannot be empty.")
    min_val = min(values)
    if min_val == 0:
        raise ValueError("Cannot divide by zero: minimum value is 0.")
    ratios = []
    for v in values:
        ratios.append(v / min_val)
    return ratios


if __name__ == "__main__":
    print(compute_ratios([2, 4, 10, 20]))
    try:
        print(compute_ratios([0, 5, 10, 20]))
    except ValueError as e:
        print("Caught expected error:", e)

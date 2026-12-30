#!/usr/bin/python3
def compute_ratios(values):
    """Divide each number by the minimum value in the list."""
    min_val = min(values)
    ratios = []
    for v in values:
        ratios.append(v / min_val)
    return ratios

if __name__ == "__main__":
    print(compute_ratios([0, 5, 10, 20]))

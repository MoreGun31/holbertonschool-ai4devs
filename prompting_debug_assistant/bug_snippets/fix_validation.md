## Bug 1 – bug1_fixed.py
- **Input**: `[10, 20, 30, 40, 50], n=3` (and edge cases `n=5`, `n=10`)
- **Expected Output**: `[30, 40, 50]` (and `[10, 20, 30, 40, 50]` for both `n=5` and `n=10`)
- **Actual Output**: `[30, 40, 50]`, `[10, 20, 30, 40, 50]`, `[10, 20, 30, 40, 50]` ✅
- **Manual Tweaks**: Used `max(0, len(items) - n)` to safely handle `n > len(items)`.

## Bug 2 – bug2_fixed.js
- **Input**: `[85, 90, 78, 92]` and `[]`
- **Expected Output**: `Average: 86.25` and `Empty Average: 0`
- **Actual Output**: `Average: 86.25` and `Empty Average: 0` ✅
- **Manual Tweaks**: None.

## Bug 3 – bug3_fixed.c
- **Input**: `value = 4` and `value = 7`
- **Expected Output**: `4 is even` and `7 is odd`
- **Actual Output**: `4 is even` and `7 is odd` ✅
- **Manual Tweaks**: Added a second test case (`7`) to verify odd number handling.

## Bug 4 – bug4_fixed.py
- **Input**: `[2, 4, 10, 20]` and `[0, 5, 10, 20]`
- **Expected Output**: `[1.0, 2.0, 5.0, 10.0]` and a handled `ValueError` for division by zero
- **Actual Output**: `[1.0, 2.0, 5.0, 10.0]` and `Caught expected error: Cannot divide by zero: minimum value is 0.` ✅
- **Manual Tweaks**: Added an empty list check alongside the zero-division check.

## Bug 5 – bug5_fixed.js
- **Input**: `itemPrice = "100"`, `itemTax = 15`
- **Expected Output**: `Total price: 115`
- **Actual Output**: `Total price: 115` ✅
- **Manual Tweaks**: None.

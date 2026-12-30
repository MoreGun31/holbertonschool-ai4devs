## Bug 1 – bug1_fixed.py
- **Test Command**: `python3 bug1_fixed.py`
- **Test Case 1**: Input `[10, 20, 30, 40, 50], n=3` | Expected: `[30, 40, 50]` | Actual: `[30, 40, 50]`
- **Test Case 2**: Input `[10, 20, 30, 40, 50], n=5` | Expected: `[10, 20, 30, 40, 50]` | Actual: `[10, 20, 30, 40, 50]`
- **Test Case 3**: Input `[10, 20, 30, 40, 50], n=10` | Expected: `[10, 20, 30, 40, 50]` | Actual: `[10, 20, 30, 40, 50]`
- **Status**: Fix works: ✔ (All test cases passed)

## Bug 2 – bug2_fixed.js
- **Test Command**: `node bug2_fixed.js`
- **Test Case 1**: Input `[85, 90, 78, 92]` | Expected: `Average: 86.25` | Actual: `Average: 86.25`
- **Test Case 2**: Input `[]` | Expected: `Empty Average: 0` | Actual: `Empty Average: 0`
- **Status**: Fix works: ✔ (All test cases passed)

## Bug 3 – bug3_fixed.c
- **Test Command**: `gcc bug3_fixed.c -o bug3_fixed && ./bug3_fixed`
- **Test Case 1**: Input `value = 4` | Expected: `4 is even` | Actual: `4 is even`
- **Test Case 2**: Input `value = 7` | Expected: `7 is odd` | Actual: `7 is odd`
- **Status**: Fix works: ✔ (Compiled without errors and all test cases passed)

## Bug 4 – bug4_fixed.py
- **Test Command**: `python3 bug4_fixed.py`
- **Test Case 1**: Input `[2, 4, 10, 20]` | Expected: `[1.0, 2.0, 5.0, 10.0]` | Actual: `[1.0, 2.0, 5.0, 10.0]`
- **Test Case 2**: Input `[0, 5, 10, 20]` | Expected: `Caught expected error: Cannot divide by zero: minimum value is 0.` | Actual: `Caught expected error: Cannot divide by zero: minimum value is 0.`
- **Status**: Fix works: ✔ (Zero division handled cleanly and all test cases passed)

## Bug 5 – bug5_fixed.js
- **Test Command**: `node bug5_fixed.js`
- **Test Case 1**: Input `itemPrice = "100", itemTax = 15` | Expected: `Total price: 115` | Actual: `Total price: 115`
- **Status**: Fix works: ✔ (Numeric addition verified and test case passed)

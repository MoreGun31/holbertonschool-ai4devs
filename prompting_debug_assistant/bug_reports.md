# Structured Bug Reports

## Bug Report – bug1.py
- **File Name**: `bug_snippets/bug1.py` (fixed in `bug_fixes/bug1_fixed.py`)
- **Summary**: Off-by-one error when retrieving the last `n` items of a list.
- **Root Cause**: The loop started at `range(len(items) - n + 1, len(items))`, skipping one index and returning `n - 1` elements instead of `n`.
- **Resolution**:
  - *AI Suggestion*: Change the loop start index to `len(items) - n` or use Python slicing `items[-n:]`.
  - *Manual Edit*: Used `start = max(0, len(items) - n)` to safely handle edge cases where `n > len(items)` without negative indexing issues.
- **Lesson Learned**: Always test boundary and edge cases (such as `n == len(items)` and `n > len(items)`) when working with loop indices or slices.

## Bug Report – bug2.js
- **File Name**: `bug_snippets/bug2.js` (fixed in `bug_fixes/bug2_fixed.js`)
- **Summary**: Syntax error causing the JavaScript file to fail parsing.
- **Root Cause**: A missing closing parenthesis `)` in the conditional statement `if (numbers.length === 0 {`.
- **Resolution**:
  - *AI Suggestion*: Add the missing closing parenthesis to make it `if (numbers.length === 0) {`.
  - *Manual Edit*: Added a test call with an empty array `[]` to verify the zero-length guard works at runtime.
- **Lesson Learned**: Running a linter or syntax checker early catches trivial punctuation errors immediately before deeper debugging.

## Bug Report – bug3.c
- **File Name**: `bug_snippets/bug3.c` (fixed in `bug_fixes/bug3_fixed.c`)
- **Summary**: Compilation/logical error in even-number check due to operator misuse.
- **Root Cause**: Used the assignment operator `=` instead of the equality comparison operator `==` inside `if (num % 2 = 0)`.
- **Resolution**:
  - *AI Suggestion*: Replace `=` with `==` so the condition reads `if (num % 2 == 0)`.
  - *Manual Edit*: Added a second test case (`value = 7`) in `main()` to verify both even and odd outputs.
- **Lesson Learned**: Be careful to distinguish `=` (assignment) from `==` (comparison) in C, and compile with strict warnings enabled (`-Wall -Wextra`).

## Bug Report – bug4.py
- **File Name**: `bug_snippets/bug4.py` (fixed in `bug_fixes/bug4_fixed.py`)
- **Summary**: Runtime `ZeroDivisionError` when dividing list elements by the minimum value.
- **Root Cause**: The function divided every element by `min(values)` without checking if the minimum value was `0` (or if the list was empty).
- **Resolution**:
  - *AI Suggestion*: Check `if min_val == 0:` before dividing and raise a descriptive `ValueError`.
  - *Manual Edit*: Added an explicit check for an empty input list (`if not values:`) and wrapped the test call in a `try/except ValueError` block to verify graceful error handling.
- **Lesson Learned**: Never assume numeric input arrays exclude zero or are non-empty; validate preconditions before performing division.

## Bug Report – bug5.js
- **File Name**: `bug_snippets/bug5.js` (fixed in `bug_fixes/bug5_fixed.js`)
- **Summary**: Misuse of data types resulting in string concatenation instead of numeric addition.
- **Root Cause**: `itemPrice` was passed as a string (`"100"`), so JavaScript's `+` operator coerced `itemTax` (`15`) to a string and returned `"10015"` instead of `115`.
- **Resolution**:
  - *AI Suggestion*: Explicitly convert both inputs using `Number(price) + Number(tax)` inside `addTotal`.
  - *Manual Edit*: Manually verified the output with `node bug5_fixed.js` (`Total price: 115`) and kept the `printReceipt` formatting intact so both string and numeric inputs produce a valid numeric sum.
- **Lesson Learned**: In dynamically typed languages like JavaScript, explicitly validate or coerce data types before performing arithmetic operations.

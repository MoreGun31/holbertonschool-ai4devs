## Bug 1 – bug1.py
**Intended Behavior**: Return the last `n` items of a list.  
**Issue Type**: Off-by-one error.  
**Notes**: The loop starts at `len(items) - n + 1`, skipping one element and returning `n - 1` items instead of `n`.

## Bug 2 – bug2.js
**Intended Behavior**: Calculate and return the average of an array of numbers, returning 0 if the array is empty.  
**Issue Type**: Syntax error.  
**Notes**: Missing closing parenthesis `)` in the `if (numbers.length === 0` statement.

## Bug 3 – bug3.c
**Intended Behavior**: Check whether an integer is even or odd and print the result.  
**Issue Type**: Logical / Syntax error (operator misuse).  
**Notes**: Uses the assignment operator `=` instead of the equality comparison operator `==` inside the `if` condition.

## Bug 4 – bug4.py
**Intended Behavior**: Divide every value in a list by the smallest value in that list.  
**Issue Type**: Runtime exception (`ZeroDivisionError`).  
**Notes**: Crashes when the list contains `0` as its minimum value because division by zero is not handled.

## Bug 5 – bug5.js
**Intended Behavior**: Calculate the numeric sum of an item price and its tax.  
**Issue Type**: Misuse of data types.  
**Notes**: `itemPrice` is a string (`"100"`), so the `+` operator performs string concatenation (`"10015"`) instead of numeric addition (`115`).

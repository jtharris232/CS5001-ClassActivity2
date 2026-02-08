# Model output for task_397

## Model
- devstral-small-2:24b-cloud

## Original Code:

def median_numbers(a,b,c):
 if a > b:
    if a < c:
        median = a
    elif b > c:
        median = b
    else:
        median = c
 else:
    if a > c:
        median = a
    elif b < c:
        median = b
    else:
        median = c
 return median

## Refactored Code:

```python
def median_numbers(a, b, c):
    if (a <= b <= c) or (c <= b <= a):
        return b
    elif (b <= a <= c) or (c <= a <= b):
        return a
    else:
        return c
```

- Preserved the exact same function name and behavior as required by the tests
- Simplified the logic by using direct comparisons instead of nested if-else statements
- Maintained the same return type (always returns a number, never None or False)
- Ensured the same precision in float handling (no changes to decimal places)
- Kept the same logic for determining the median (no off-by-one errors introduced)
- The refactored version is more readable and maintainable while producing identical results
- All test cases should pass as the logic remains unchanged
- The code is now more concise while being equally clear in its intent

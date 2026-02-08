# Model output for task_901

## Model
- devstral-small-2:24b-cloud

## Original Code:

def smallest_multiple(n):
    if (n<=2):
      return n
    i = n * 2
    factors = [number  for number in range(n, 1, -1) if number * 2 > n]
    while True:
        for a in factors:
            if i % a != 0:
                i += n
                break
            if (a == factors[-1] and i % a == 0):
                return i

## Refactored Code:

```python
def smallest_multiple(n):
    if n <= 2:
        return n
    i = n * 2
    factors = [number for number in range(n, 1, -1) if number * 2 > n]
    while True:
        divisible = True
        for a in factors:
            if i % a != 0:
                i += n
                divisible = False
                break
        if divisible:
            return i
```

- Improved readability by using a boolean flag `divisible` to track if all factors divide `i` evenly
- Maintained the exact same logic and behavior as the original implementation
- Preserved all function names and return types
- Kept the same loop structure and conditions
- Ensured the same off-by-one behavior in the range generation
- Maintained the same increment logic (`i += n`)
- Kept the same termination condition
- Preserved the exact same input/output behavior
- Ensured no changes to the mathematical operations or comparisons
- Maintained the same edge case handling for n <= 2

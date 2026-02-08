# Model output for task_144

## Model
- devstral-small-2:24b-cloud

## Original Code:

def sum_Pairs(arr,n): 
    sum = 0
    for i in range(n - 1,-1,-1): 
        sum += i*arr[i] - (n-1-i) * arr[i] 
    return sum

## Refactored Code:

```python
def sum_Pairs(arr, n):
    total = 0
    for i in range(n - 1, -1, -1):
        total += i * arr[i] - (n - 1 - i) * arr[i]
    return total
```

- Renamed the variable `sum` to `total` to avoid shadowing the built-in `sum()` function
- Maintained the exact same logic and behavior as the original implementation
- Preserved all function parameters and return types
- Kept the same loop structure and calculation logic
- Ensured no changes to the mathematical operations or their order
- Maintained the same range and step values in the loop
- Preserved the exact same return value calculation
- Kept all variable names and their usage consistent with the original
- Ensured the function signature remains unchanged for test compatibility

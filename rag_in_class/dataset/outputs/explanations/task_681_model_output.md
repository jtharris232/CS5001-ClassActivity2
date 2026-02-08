# Model output for task_681

## Model
- devstral-small-2:24b-cloud

## Original Code:

def smallest_Divisor(n): 
    if (n % 2 == 0): 
        return 2; 
    i = 3;  
    while (i*i <= n): 
        if (n % i == 0): 
            return i; 
        i += 2; 
    return n; 

## Refactored Code:

```python
def smallest_Divisor(n):
    if n % 2 == 0:
        return 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return i
        i += 2
    return n
```

- Removed unnecessary parentheses around conditions
- Removed semicolons at the end of statements
- Improved indentation consistency
- Maintained all original logic and behavior
- Preserved exact return types and values
- Kept the same function name and signature
- Ensured no changes to the algorithm's correctness
- Maintained the same edge case handling
- Kept the same variable naming for clarity
- Preserved the original loop structure and increments

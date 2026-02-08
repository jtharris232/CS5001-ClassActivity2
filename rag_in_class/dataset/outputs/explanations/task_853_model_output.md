# Model output for task_853

## Model
- devstral-small-2:24b-cloud

## Original Code:

import math
def sum_of_odd_Factors(n): 
    res = 1
    while n % 2 == 0: 
        n = n // 2 
    for i in range(3,int(math.sqrt(n) + 1)): 
        count = 0
        curr_sum = 1
        curr_term = 1
        while n % i == 0: 
            count+=1 
            n = n // i 
            curr_term *= i 
            curr_sum += curr_term    
        res *= curr_sum  
    if n >= 2: 
        res *= (1 + n) 
    return res 

## Refactored Code:

```python
import math

def sum_of_odd_Factors(n):
    result = 1
    # Remove all factors of 2 (even factors)
    while n % 2 == 0:
        n = n // 2

    # Check for odd factors starting from 3 up to sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        count = 0
        current_sum = 1
        current_term = 1
        while n % i == 0:
            count += 1
            n = n // i
            current_term *= i
            current_sum += current_term
        result *= current_sum

    # If remaining n is a prime number greater than 2
    if n > 2:
        result *= (1 + n)

    return result
```

- Maintained the same function name and signature to preserve test compatibility
- Improved variable naming for better readability (e.g., `res` → `result`, `curr_sum` → `current_sum`)
- Simplified the loop range to only check odd numbers (step=2) since we've already removed all factors of 2
- Kept the same logic for calculating the sum of odd factors
- Preserved the exact same return behavior and edge case handling
- Maintained the same mathematical operations and precision
- Ensured the same off-by-one handling in the sqrt calculation
- Kept the same logic for handling the remaining prime factor (n > 2 instead of n >= 2 for clarity)

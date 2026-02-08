# Model output for task_453

## Model
- devstral-small-2:24b-cloud

## Original Code:

import math 
def sumofFactors(n) : 
    if (n % 2 != 0) : 
        return 0
    res = 1
    for i in range(2, (int)(math.sqrt(n)) + 1) :    
        count = 0
        curr_sum = 1
        curr_term = 1
        while (n % i == 0) : 
            count= count + 1
            n = n // i 
            if (i == 2 and count == 1) : 
                curr_sum = 0
            curr_term = curr_term * i 
            curr_sum = curr_sum + curr_term 
        res = res * curr_sum  
    if (n >= 2) : 
        res = res * (1 + n) 
    return res 

## Refactored Code:

```python
import math

def sumofFactors(n):
    if n % 2 != 0:
        return 0

    res = 1
    for i in range(2, int(math.sqrt(n)) + 1):
        count = 0
        curr_sum = 1
        curr_term = 1
        while n % i == 0:
            count += 1
            n = n // i
            if i == 2 and count == 1:
                curr_sum = 0
            curr_term *= i
            curr_sum += curr_term
        res *= curr_sum

    if n >= 2:
        res *= (1 + n)

    return res
```

- Maintained the exact same logic and behavior as the original implementation
- Improved readability by using consistent spacing and indentation
- Preserved all return types and decimal precision
- Kept all function names and parameter names unchanged
- Ensured no off-by-one errors were introduced
- Maintained the same control flow and loop structures
- Kept the same variable naming for test compatibility
- Preserved the original mathematical operations and calculations
- Ensured the same edge case handling (odd numbers return 0)
- Maintained the exact same output for all possible inputs

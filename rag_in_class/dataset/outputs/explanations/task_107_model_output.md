# Model output for task_107

## Model
- devstral-small-2:24b-cloud

## Original Code:

def count_Hexadecimal(L,R) :  
    count = 0;  
    for i in range(L,R + 1) : 
        if (i >= 10 and i <= 15) : 
            count += 1;  
        elif (i > 15) : 
            k = i;  
            while (k != 0) :  
                if (k % 16 >= 10) : 
                    count += 1;  
                k = k // 16;  
    return count;  

## Refactored Code:

```python
def count_Hexadecimal(L, R):
    count = 0
    for i in range(L, R + 1):
        if 10 <= i <= 15:
            count += 1
        elif i > 15:
            k = i
            while k != 0:
                if k % 16 >= 10:
                    count += 1
                k = k // 16
    return count
```

- Improved code formatting and readability by using consistent indentation and spacing.
- Simplified the condition `if (i >= 10 and i <= 15)` to `if 10 <= i <= 15` for better readability.
- Removed unnecessary parentheses in conditions and expressions.
- Maintained the exact same logic and functionality as the original implementation.
- Ensured the function name and return type remain unchanged to preserve test compatibility.
- Kept the same variable names and loop structures to avoid any logical changes.
- Preserved the exact same behavior, including edge cases and off-by-one errors if any.

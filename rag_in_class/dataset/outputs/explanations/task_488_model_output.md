# Model output for task_488

## Model
- devstral-small-2:24b-cloud

## Original Code:

import math
def area_pentagon(a):
  area=(math.sqrt(5*(5+2*math.sqrt(5)))*pow(a,2))/4.0
  return area

## Refactored Code:

```python
import math

def area_pentagon(a):
    """Calculate the area of a regular pentagon with side length a."""
    constant = math.sqrt(5 * (5 + 2 * math.sqrt(5))) / 4.0
    return constant * (a ** 2)
```

- Preserved the exact mathematical formula for pentagon area calculation
- Improved readability by separating the constant calculation from the final multiplication
- Maintained the same return type (float) and precision
- Kept the function name and signature unchanged
- Used more Pythonic exponentiation (a ** 2 instead of pow(a, 2))
- Added a docstring to explain the function's purpose
- Maintained the same behavior for all input values
- Ensured no changes to the mathematical logic or edge cases

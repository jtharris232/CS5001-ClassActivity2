# Model output for task_252

## Model
- devstral-small-2:24b-cloud

## Original Code:

import cmath  
def convert(numbers):    
  num = cmath.polar(numbers)  
  return (num) 

## Refactored Code:

```python
import cmath

def convert(numbers):
    """Convert a complex number to its polar form (magnitude and phase in radians)."""
    return cmath.polar(numbers)
```

- Preserved the exact same function name and behavior as required by the tests
- Removed unnecessary variable assignment (`num`) to simplify the code
- Added a docstring to improve readability and maintainability
- Maintained the same return type (tuple of float and float)
- Kept the same import statement for `cmath`
- Ensured no changes to the logic or functionality
- The refactored code is more concise while being equally clear
- All test cases should pass without any modifications to behavior

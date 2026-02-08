# Model output for task_392

## Model
- devstral-small-2:24b-cloud

## Original Code:

def get_max_sum (n):
	res = list()
	res.append(0)
	res.append(1)
	i = 2
	while i<n + 1:
		res.append(max(i, (res[int(i / 2)] 
						+ res[int(i / 3)] +
							res[int(i / 4)]
						+ res[int(i / 5)])))
		i = i + 1
	return res[n]

## Refactored Code:

```python
def get_max_sum(n):
    if n == 0:
        return 0
    if n == 1:
        return 1

    res = [0, 1]
    for i in range(2, n + 1):
        max_val = max(i, res[i // 2] + res[i // 3] + res[i // 4] + res[i // 5])
        res.append(max_val)

    return res[n]
```

- Preserved the exact logic and behavior of the original function
- Improved readability by using a for loop instead of while loop
- Used integer division (//) instead of int() for clarity
- Maintained the same return type (int) for all cases
- Kept the function name and signature unchanged
- Ensured the same output for all inputs, including edge cases
- Removed unnecessary list initialization with append(0) and append(1)
- Maintained the same off-by-one handling in the loop range
- Preserved the exact same calculation logic for max values
- Kept the same return value for n=0 and n=1 cases

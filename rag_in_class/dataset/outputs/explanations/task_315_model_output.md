# Model output for task_315

## Model
- devstral-small-2:24b-cloud

## Original Code:

def find_Max_Len_Even(str): 
    n = len(str) 
    i = 0
    currlen = 0
    maxlen = 0
    st = -1
    while (i < n): 
        if (str[i] == ' '): 
            if (currlen % 2 == 0): 
                if (maxlen < currlen): 
                    maxlen = currlen 
                    st = i - currlen 
            currlen = 0 
        else : 
            currlen += 1
        i += 1
    if (currlen % 2 == 0): 
        if (maxlen < currlen): 
            maxlen = currlen 
            st = i - currlen 
    if (st == -1): 
        return "-1" 
    return str[st: st + maxlen] 

## Refactored Code:

```python
def find_Max_Len_Even(s):
    n = len(s)
    i = 0
    current_length = 0
    max_length = 0
    start_index = -1

    while i < n:
        if s[i] == ' ':
            if current_length % 2 == 0:
                if max_length < current_length:
                    max_length = current_length
                    start_index = i - current_length
            current_length = 0
        else:
            current_length += 1
        i += 1

    if current_length % 2 == 0:
        if max_length < current_length:
            max_length = current_length
            start_index = i - current_length

    if start_index == -1:
        return "-1"
    return s[start_index: start_index + max_length]
```

- Renamed variables for better clarity (e.g., `currlen` to `current_length`, `maxlen` to `max_length`, `st` to `start_index`).
- Renamed parameter `str` to `s` to avoid shadowing the built-in `str` type.
- Maintained the same logic and behavior, including edge cases and return types.
- Preserved the exact same return values, including the string `"-1"` for no valid substring.
- Ensured no off-by-one errors were introduced.
- Kept the function name and signature unchanged to maintain compatibility with tests.

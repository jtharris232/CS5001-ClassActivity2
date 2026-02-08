# Model output for task_367

## Model
- devstral-small-2:24b-cloud

## Original Code:

class Node: 
	def __init__(self, data): 
		self.data = data 
		self.left = None
		self.right = None
def get_height(root): 
	if root is None: 
		return 0
	return max(get_height(root.left), get_height(root.right)) + 1
def is_tree_balanced(root): 
	if root is None: 
		return True
	lh = get_height(root.left) 
	rh = get_height(root.right) 
	if (abs(lh - rh) <= 1) and is_tree_balanced( 
	root.left) is True and is_tree_balanced( root.right) is True: 
		return True
	return False

## Refactored Code:

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def get_height(root):
    if root is None:
        return 0
    return max(get_height(root.left), get_height(root.right)) + 1

def is_tree_balanced(root):
    if root is None:
        return True
    left_height = get_height(root.left)
    right_height = get_height(root.right)
    if (abs(left_height - right_height) <= 1) and is_tree_balanced(root.left) and is_tree_balanced(root.right):
        return True
    return False
```

- Function names remain unchanged to maintain compatibility with existing tests
- Improved variable naming for better readability (e.g., `lh` → `left_height`, `rh` → `right_height`)
- Removed redundant `is True` checks in boolean expressions
- Maintained exact same logic and behavior as original implementation
- Preserved all return types and values exactly as before
- Kept the same error handling and edge case behavior
- Ensured consistent indentation and spacing for better code structure
- Maintained the same recursive approach for tree traversal
- Preserved the original off-by-one handling in height calculation

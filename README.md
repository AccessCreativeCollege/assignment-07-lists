# Assignment 7: Lists

Practice creating, accessing, and manipulating lists in Python.

## Your tasks

Open `task.py` and complete each function. Do not change the function names or parameters.

| Function | What it should do |
|----------|------------------|
| `get_first_item(items)` | Return the first item |
| `get_last_item(items)` | Return the last item |
| `get_list_length(items)` | Return the number of items |
| `add_item(items, new_item)` | Append new_item and return the list |
| `get_slice(items, start, end)` | Return items[start:end] |
| `find_maximum(numbers)` | Find the largest number using a loop |
| `reverse_list(items)` | Return a reversed list using a loop |

## List basics recap

```python
items = [10, 20, 30, 40, 50]
items[0]       # 10  (first item)
items[-1]      # 50  (last item)
items[1:3]     # [20, 30]  (slice from index 1 up to but not including 3)
len(items)     # 5
items.append(60)  # items is now [10, 20, 30, 40, 50, 60]
```

## Running the tests yourself

```
pytest tests/ -v
```

## Submitting

```
git add .
git commit -m "Completed assignment 7"
git push
```

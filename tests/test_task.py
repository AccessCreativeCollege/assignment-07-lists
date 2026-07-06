import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from task import get_first_item, get_last_item, get_list_length, add_item, get_slice, find_maximum, reverse_list


def test_file_imports_without_errors():
    """task.py must import without crashing."""
    try:
        import task
    except Exception as e:
        pytest.fail(
            f"task.py failed to import with error: {e}\n"
            "Fix any syntax errors before running other tests."
        )


def test_get_first_item():
    """get_first_item() must return the first element."""
    assert get_first_item([10, 20, 30]) == 10, (
        "get_first_item([10, 20, 30]) should return 10.\n"
        "Use index [0] to get the first item."
    )
    assert get_first_item(["a", "b", "c"]) == "a", (
        "get_first_item(['a', 'b', 'c']) should return 'a'."
    )
    assert get_first_item([42]) == 42, (
        "get_first_item([42]) should return 42 for a single-item list."
    )


def test_get_last_item():
    """get_last_item() must return the last element."""
    assert get_last_item([10, 20, 30]) == 30, (
        "get_last_item([10, 20, 30]) should return 30.\n"
        "Use index [-1] to get the last item."
    )
    assert get_last_item(["a", "b", "c"]) == "c", (
        "get_last_item(['a', 'b', 'c']) should return 'c'."
    )
    assert get_last_item([42]) == 42, (
        "get_last_item([42]) should return 42 for a single-item list."
    )


def test_get_list_length():
    """get_list_length() must return the number of items."""
    assert get_list_length([10, 20, 30]) == 3, (
        "get_list_length([10, 20, 30]) should return 3. Use len()."
    )
    assert get_list_length([]) == 0, (
        "get_list_length([]) should return 0 for an empty list."
    )
    assert get_list_length([1]) == 1, (
        "get_list_length([1]) should return 1."
    )


def test_add_item():
    """add_item() must append the new item and return the list."""
    assert add_item([1, 2], 3) == [1, 2, 3], (
        "add_item([1, 2], 3) should return [1, 2, 3].\n"
        "Use .append() to add the item then return the list."
    )
    assert add_item([], 5) == [5], (
        "add_item([], 5) should return [5]."
    )
    assert add_item([1, 2, 3], 4) == [1, 2, 3, 4], (
        "add_item([1, 2, 3], 4) should return [1, 2, 3, 4]."
    )


def test_get_slice():
    """get_slice() must return the correct slice."""
    assert get_slice([10, 20, 30, 40, 50], 1, 3) == [20, 30], (
        "get_slice([10, 20, 30, 40, 50], 1, 3) should return [20, 30].\n"
        "Use list slicing: items[start:end]"
    )
    assert get_slice([1, 2, 3, 4, 5], 0, 3) == [1, 2, 3], (
        "get_slice([1, 2, 3, 4, 5], 0, 3) should return [1, 2, 3]."
    )
    assert get_slice([1, 2, 3, 4, 5], 2, 5) == [3, 4, 5], (
        "get_slice([1, 2, 3, 4, 5], 2, 5) should return [3, 4, 5]."
    )


def test_find_maximum_basic():
    """find_maximum() must return the largest number."""
    assert find_maximum([3, 1, 4, 1, 5, 9]) == 9, (
        "find_maximum([3, 1, 4, 1, 5, 9]) should return 9.\n"
        "Start with the first item as your best guess, then loop and update if you find a bigger one."
    )
    assert find_maximum([1]) == 1, (
        "find_maximum([1]) should return 1 for a single-item list."
    )
    assert find_maximum([5, 5, 5]) == 5, (
        "find_maximum([5, 5, 5]) should return 5 when all values are equal."
    )


def test_find_maximum_negative():
    """find_maximum() must handle negative numbers."""
    assert find_maximum([-3, -1, -4]) == -1, (
        "find_maximum([-3, -1, -4]) should return -1.\n"
        "Make sure you start with the first item, not 0, as your initial maximum."
    )


def test_reverse_list_basic():
    """reverse_list() must return items in reverse order."""
    assert reverse_list([1, 2, 3]) == [3, 2, 1], (
        "reverse_list([1, 2, 3]) should return [3, 2, 1].\n"
        "Build a new empty list and insert items from the end of the original."
    )
    assert reverse_list([1]) == [1], (
        "reverse_list([1]) should return [1] for a single-item list."
    )
    assert reverse_list([]) == [], (
        "reverse_list([]) should return [] for an empty list."
    )


def test_reverse_list_returns_new_list():
    """reverse_list() must return a list."""
    result = reverse_list([1, 2, 3])
    assert isinstance(result, list), (
        f"reverse_list() should return a list but got {type(result).__name__}."
    )

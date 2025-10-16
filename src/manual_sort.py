# src/manual_sort.py
import random

def _key_value(d, key):
    # Return tuple: (is_none, value) so None sorts after real values
    v = d.get(key)
    return (v is None, v)

def _partition(arr, low, high, key):
    # choose pivot randomly to avoid worst-case behavior
    pivot_index = random.randint(low, high)
    pivot = arr[pivot_index]
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    store_index = low
    pivot_key = _key_value(pivot, key)

    for i in range(low, high):
        if _key_value(arr[i], key) <= pivot_key:
            arr[store_index], arr[i] = arr[i], arr[store_index]
            store_index += 1

    arr[store_index], arr[high] = arr[high], arr[store_index]
    return store_index

def quicksort_dicts_by_key(records, key):
    """
    Iterative quicksort (in-place) on list of dicts by `key`.
    Returns the same list (sorted).
    Handles None/missing keys by placing them at the end.
    """
    if not records or len(records) < 2:
        return records

    stack = [(0, len(records) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            p = _partition(records, low, high, key)
            # push larger partition first (optional)
            if p - 1 - low > high - (p + 1):
                stack.append((low, p - 1))
                stack.append((p + 1, high))
            else:
                stack.append((p + 1, high))
                stack.append((low, p - 1))
    return records

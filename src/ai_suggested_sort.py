
def sort_dicts_by_key(data_list, key):
    """
    Robust sorting of a list of dictionaries by `key`.
    - If a dict doesn't have `key` or its value is None, it will be placed after entries
      that have real values.
    - Preserves all items (does not drop entries).
    """
    return sorted(data_list, key=lambda x: (x.get(key) is None, x.get(key)))

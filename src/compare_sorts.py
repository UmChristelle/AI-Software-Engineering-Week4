# src/compare_sorts.py
import timeit
import random
from manual_sort import quicksort_dicts_by_key
from ai_suggested_sort import sort_dicts_by_key

# Generate a random list of dictionaries with "age" values
def generate_data(n=2000):
    return [{"name": f"Person{i}", "age": random.randint(1, 100)} for i in range(n)]

def test(n):
    data = generate_data(n)

    # Built-in sorted()
    t1 = timeit.timeit(lambda: sorted(data, key=lambda x: (x.get("age") is None, x.get("age"))), number=10)

    # AI-suggested sort (uses Python sorted under the hood)
    t2 = timeit.timeit(lambda: sort_dicts_by_key(data.copy(), "age"), number=10)

    # Manual quicksort implementation
    t3 = timeit.timeit(lambda: quicksort_dicts_by_key(data.copy(), "age"), number=10)

    print(f"sorted() time: {t1}")
    print(f"AI suggested sort time: {t2}")
    print(f"manual quicksort time: {t3}")

if __name__ == "__main__":
    test(2000)

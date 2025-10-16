import random, timeit
from ai_suggested_sort import sort_dicts_by_key
from manual_sort import quicksort_dicts_by_key

def generate(n):
    data = []
    for i in range(n):
        # random ages with some missing keys
        data.append({"id": i, "age": random.choice([random.randint(18,80), None])})
    random.shuffle(data)
    return data

def test(n=10000):
    data = generate(n)
    data_copy = [d.copy() for d in data]

    t1 = timeit.timeit(lambda: sort_dicts_by_key(data, "age"), number=10)
    t2 = timeit.timeit(lambda: quicksort_dicts_by_key(data_copy, "age") or data_copy, number=10)
    print("sorted() time:", t1)
    print("quicksort (python) time:", t2)

if __name__ == "__main__":
    test(2000)

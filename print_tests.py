from random import randint
from collections import Counter

from functions import minMaxAvg, update_with_first_removing
from functions import get_occurrences_counts, get_counts_strings
from unittest_print import print_results, print_test

N_TESTS = 10
N_ITEMS = 1022

for _ in range(N_TESTS):
    numbers: list[int] = [randint(1, 100) for _ in range(randint(0, N_ITEMS))]
    str_numbers: list[str] = [str(num) for num in numbers]
    str_count = Counter(str_numbers)
    counts_list = \
        [f'{k}=>{-v}' for v, k in sorted(
            (-v, k) for k, v in str_count.items())]
    reverse_count_dict = {}
    for k, v in str_count.items():
        reverse_count_dict.setdefault(v, []).append(k)
    reverse_count_dict = {
        k: sorted(v) for k, v in reverse_count_dict.items()}
    if len(numbers) == 0:
        print_test(
            "minMaxAvg", {}, minMaxAvg(numbers))
    else:
        print_test(
            "minMaxAvg", {
                'min': min(numbers), 'max': max(numbers),
                'avg': round(sum(numbers)/len(numbers))}, minMaxAvg(numbers))
    print_test(
        "get_occurrences_counts", counts_list,
        get_occurrences_counts(str_numbers))
    print_test(
        "get_counts_strings", reverse_count_dict,
        get_counts_strings(str_numbers))

print_test(
    "minMaxAvg empty", {}, minMaxAvg([]))

tests_for_cache = [
    ({}, ('a', 1), 3),
    ({'a': 1, 'b': 2}, ('a', 5), 3),
    ({'a': 1, 'b': 2}, ('c', 5), 3),
    ({'a': 1, 'b': 2, 'c': 5}, ('c', 1), 3),
    ({'a': 1, 'b': 2, 'c': 3}, ('d', 5), 3)
    ]
tests_for_cache_expected = [
    {'a': 1},
    {'a': 5, 'b': 2},
    {'a': 1, 'b': 2, 'c': 5},
    {'a': 1, 'b': 2, 'c': 1},
    {'b': 2, 'c': 3, 'd': 5}]
for i in range(len(tests_for_cache)):
    update_with_first_removing(*tests_for_cache[i])
    print_test(
        "update_with_first_removing", list(tests_for_cache_expected[i].items()),
        list(tests_for_cache[i][0].items()))


# from definition (doc-strings)
docstring_strings = ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]

print_test(
    "get_occurrences_counts docstring example",
    ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"],
    get_occurrences_counts(docstring_strings))

print_test(
    "get_counts_strings docstring example",
    {3: ["lmn"], 2: ["y"], 1: ["a", "ab", "vs"]},
    get_counts_strings(docstring_strings))

docstring_cache = {"a": 10, "b": 20, "c": 30}

update_with_first_removing(docstring_cache, ("a", 40), 3)
print_test(
    "update_with_first_removing docstring example (update)",
    [("a", 40), ("b", 20), ("c", 30)],
    list(docstring_cache.items()))

update_with_first_removing(docstring_cache, ("d", 40), 3)
print_test(
    "update_with_first_removing docstring example (add with removing)",
    [("b", 20), ("c", 30), ("d", 40)],
    list(docstring_cache.items()))

print_results()
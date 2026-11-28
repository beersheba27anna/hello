from random import randint
from collections import Counter

from functions import minMaxAvg, update_with_first_removing
from functions import get_occurrences_counts, get_counts_strings
from unittest_print import print_results, print_test

N_TESTS = 10
N_ITEMS = 1022

for _ in range(N_TESTS):
    numbers: list[int] = [randint(1, 100000) for _ in range(randint(0, N_ITEMS))]
    str_numbers: list[str] = [str(num) for num in numbers]
    str_count = Counter(str_numbers)
    counts_list = [f'{k}=>{v}' for k, v in str_count.items()]
    reverse_count_dict = {v: k for k, v in str_count.items()}
    if len(numbers) == 0:
        print_test(
            "minMaxAvg", {
                'min': min(numbers), 'max': max(numbers),
                'avg': int(sum(numbers)/len(numbers))}, minMaxAvg(numbers))
    else:
        print_test(
            "minMaxAvg", {
                'min': min(numbers), 'max': max(numbers),
                'avg': int(sum(numbers)/len(numbers))}, minMaxAvg(numbers))
    print_test(
        "get_occurrences_counts", counts_list, get_occurrences_counts(numbers))
    print_test(
        "get_counts_strings", reverse_count_dict, get_counts_strings(numbers))

print_test(
    "minMaxAvg empty", {}, minMaxAvg(numbers))

tests_for_cache = [
    ({}, ('a', 1), 3),
    ({'a': 1, 'b': 2},('a', 5), 3),
    ({'a': 1, 'b': 2},('c', 5), 3),
    ({'a': 1, 'b': 2, 'c': 5},('c', 1), 3),
    ({'a': 1, 'b': 2, 'c': 3},('d', 5), 3)
    ]
tests_for_cache_expected = [
    {'a': 3},
    {'a': 1, 'b': 5},
    {'a': 5, 'b': 2},
    {'a': 1, 'b': 2, 'c': 5},
    {'a': 1, 'b': 2, 'c': 1},
    {'a': 1, 'b': 2, 'd': 5}]
for i in range(len(tests_for_cache)):
    print_test(
        "get_occurrences_counts", tests_for_cache_expected[i],
        update_with_first_removing(*tests_for_cache[i]))
        

print_results()
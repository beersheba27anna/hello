from functools import reduce
from itertools import islice


def __statistics_accumulator(
        accumulated: dict[str, int],
        next_value: int) -> dict[str, int]:
    accumulated['min'] = min(
            accumulated.get('min', next_value),
            next_value)
    accumulated['max'] = max(
            accumulated.get('max', next_value),
            next_value)
    accumulated['sum'] = accumulated.get('sum', 0) + next_value
    return accumulated


def minMaxAvg(numbers: list[int]) -> dict[str, int]:
    """
    returns dictionary with minimal, maximal and rounded to int avg values
    that is dictionary with three pairs if list isn't empty and with no pairs otherwise
    additional requirement: to use function "reduce" (from functools import reduce)
    """
    result = reduce(
        __statistics_accumulator, numbers, {})
    if len(numbers) > 0:
        result.update({'avg': round(result['sum'] / len(numbers))})
        del result['sum']
    return result


def get_occurrences_counts(strings: list[str]) -> list[str]:
    """
    returns list of ordered strings
    each output string should have the following structure
    <string from the input list>=><occurrencies count>
    The output list should be sorted by two criteria:
      descending order of counts and ascending order of strings themselves
      example: input list is ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]
      the output list is ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"]
    """
    count_strings = get_counts_strings(strings)

    return [f'{text}=>{count}'
        for count in sorted(count_strings.keys(), reverse=True)
        for text in count_strings[count]]


def __simple_counter(
        accumulator: dict[str, int], value: str
        ) -> dict[str, int]:
    accumulator[value] = accumulator.get(value, 0) + 1
    return accumulator


def __key_accumulator[K, T](
        accumulator: dict[T, list[K]],
        key_value_pair: tuple[K, T]) -> dict[T, list[K]]:
    key, value = key_value_pair
    accumulator.setdefault(value, []).append(key)
    return accumulator


def get_counts_strings(
        strings: list[str]) -> dict[int, list[str]]:
    """
    returns dictionary with an occurrence count as a key and sorted list of
      strings with the count
    example:  input list is ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"],
    output dict is {3:["lmn"], 2:["y"], 1:["a","ab","vs"]} 
    """
    str_counts = reduce(
        __simple_counter, strings, {})
    count_reverse_str_list = reduce(
        __key_accumulator, str_counts.items(), {})
    return {count: sorted(str_list)
        for count, str_list in count_reverse_str_list.items()}


def update_with_first_removing[K, V](
    cache: dict[K, V], entry: tuple[K, V], limit: int) -> None:
    """
    if "cache" dictionary already has a key-value pair with first item of a given "entry" as the key
    the key-value pair will be updated with second item of the entry 
    if "cache" dictionary doesn't have a such key-value pair the given "entry" should be added.
    But if the adding new pair will exeed a "limit" the first pair (isertion order) should be deleted
    Example: "cache" - {"a":10, "b":20, "c":30} update_with_first_removing(cache, ("a", 40),3) will update pair with key "a"
    and cache will be {"a":40, "b":20, "c":30}; update_with_first_removing(cache, ("d", 40),3) will add new pair,but
    remove the first one, so cache will be { "b":20, "c":30, "d":40}
    """
    cache.update({entry[0]: entry[1]})
    if len(cache) > limit:
        del cache[list(islice(cache, 1))[0]]
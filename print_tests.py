
from unittest_print import print_test, print_results
import functions
from importlib import reload
"""
think how to test the get_breaking_point function with no direct access
 the __breaking_point global variable
"""


def __current_previous_validity(number: int)->bool:
    result_before, result_current = False, False
    try:
        functions.access_point(number - 1)
        result_before = True
        functions.access_point(number)
        result_current = True
    except Exception:
        pass
    return (result_before, result_current) == (True, False)


NUMBER_OF_TESTS = 100
for _ in range(NUMBER_OF_TESTS):
    reload(functions)
    number = functions.get_breaking_point()
    print_test(f"Breaking point number {number} passes test",
        expected=True, actual=__current_previous_validity(number))

print_results()
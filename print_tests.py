
from unittest_print import print_test, print_results
from functions import validate_expr


valid1 = "(a+20* (10 - c12) // 1000) ** 3 *-10"
valid2 = "(-abc)"
valid3 = " 10.25 //-3 "
valid4 = "-abc"
valid5 = "a--b"

invalid1_1 = "(a+20* (10 - c12) // 1000) ** 3 *- 10"  #space after sign - 10
invalid1_2 = "(a+20* ((10 - c12) // 1000) ** 3 *- 10"  #unbalanced parrenthesis ((10..
invalid1_3 = "((a+20* )(10 - c12) // 1000) ** 3 *-10"  #closed ) before 10
invalid1_4 = "(a+20* (10 -- c12) // 1000) ** 3 *-10"  # -- disallowed operator
invalid2_1 = "(-a bc)"  # disallowed Python name
invalid3_1 = "10..25 //-3"  #two dots in row
invalid3_2 = "10.25 0 //-3"  #no operator between two numbers
print_test(f"{valid1}",\
    ("a+20*10-c12//1000**3*-10", ["a","20","10","c12",\
    "1000","3", "-10"], ["","+","*","-","//","**","*", ""]),\
    validate_expr(valid1))
print_test(f"{valid2}", ("-abc",["-abc"],["", ""]), validate_expr(valid2))
print_test(f"{valid3}",
    ("10.25//-3",["10.25","-3"],["","//",""]),
    validate_expr(valid3))
print_test(f"{valid4}", ("-abc",["-abc"],["", ""]), validate_expr(valid4))
print_test(f"{valid5}", ("a--b",["a", "-b"],["", "-", ""]), validate_expr(valid5))


print_test(f"{invalid1_1}", None, validate_expr(invalid1_1))
print_test(f"{invalid1_2}", None, validate_expr(invalid1_2))
print_test(f"{invalid1_3}", None, validate_expr(invalid1_3))
print_test(f"{invalid1_4}", None, validate_expr(invalid1_4))
print_test(f"{invalid2_1}", None, validate_expr(invalid2_1))
print_test(f"{invalid3_1}", None, validate_expr(invalid3_1))
print_test(f"{invalid3_2}", None, validate_expr(invalid3_2))

print_results()

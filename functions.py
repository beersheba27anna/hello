import re
from string import ascii_letters, digits

OPERAND_CHARACTERS = '*/+-%'


def expression_characters(expr: str)->bool:
    unallowed_characters =\
        set(expr).difference(OPERAND_CHARACTERS
            ).difference(ascii_letters).difference(digits).difference('_ ().')
    return len(unallowed_characters) == 0


def expression_match_indexator(
        m: re.Match[str], variable_type:str,
        storage: dict[str, str])->str:
    next_index = len(storage)
    variable_name = f'<{next_index}{variable_type}>'
    variable_value = m.group(0).strip().strip('()')
    if variable_type != 'P' and variable_value[0] == '-':
        variable_name = variable_value[1:]
        variable_value = f'-{storage[variable_name]}'

    storage.update({variable_name: variable_value})
    return variable_name

def expression_collector(
        m: re.Match[str],
        variable_storage: dict[str, str],
        operator_storage: dict[str, str])->str:
    detected_groups = m.groups()
    next_index = len(variable_storage)
    variable_name = f'<{next_index}E>'
    if detected_groups[2] is not None:
        operator = operator_storage[detected_groups[2]]
        arg1 = variable_storage[detected_groups[1]]
        arg2 = variable_storage[detected_groups[3]]
        value = f'{arg1}{operator}{arg2}'
    else:
        variable_name = detected_groups[0]
        value = variable_storage[detected_groups[0]]
    variable_storage.update({variable_name: value})
    return variable_name

def extract_operators(
        m: re.Match[str], operator_storage: dict[str, str],
        operator_list: list[str])->str:
    variable_name = m.group(0)
    operator_list.append(operator_storage[variable_name])
    return variable_name

def bracket_collapse(
        current_expression: str,
        names_to_values: dict[str, str],
        operator_to_names: dict[str, str])->str:

    operator_count = current_expression.count('<')
    expr_size = len(current_expression)

    current_size = operator_count, expr_size
    old_size = current_size[0] + 1, current_size[1]

    expression_pattern = re.compile(
        r'(?:\((<\d+E>)\))|(?:(<\d+E>)(<\d+P>)(<\d+E>))')

    while old_size > current_size:
        old_size = current_size
        current_expression = re.sub(
            expression_pattern,
            lambda m: expression_collector(
                m, variable_storage=names_to_values,
                operator_storage=operator_to_names),
            current_expression)

        operator_count = current_expression.count('<')
        expr_size = len(current_expression)
        current_size = operator_count, expr_size

    return current_expression


def validate_expr(expr:str)->tuple[str, list[str], list[str]]|None:
    """
    'expr' - string with arithmetic Python expression (no function calls inside an expression)
    may contain - operands, operators, parrentheses, spaces
    operands - either number ( like 10, -20, 10.2, -25.4, etc.)
      or Python name (like count, flag, mode123, etc. )
    returns - if expression is a valid one, tuple with following:
    - an initial expression but with neither spaces nor parrenthesses
    - list of operands in the expression order (before getting operands spaces and parrentheses should be removed)
    - list of operators in the expression order (the first and the last elements are empty strings)
    Validation should be performed in two steps:
    1. By iterating all characters of an input string there should be validated 
    balancing of the parrentheses, each opened parrenthesis '(' should have the closed on ')'
    2. Validating expression against regex taking into consideration the following
     - only allowed operands (number  or Python name)
     - only allowed operators (+,-,*,/, //, **, %)
     - open parrenthesses may reside only before operand
     - close parrenthesses may reside only after operand
     - sign '-' should be linked part of operand with no a space
     - an operator may reside only between two operands
    """
    result = None
    expr = re.sub(r'\s+', ' ', expr)
    if expression_characters(expr):
        # can use <...> in replacement safely <> not in allowed characters
        operator_regexp = r'//|\*\*|\+|\*|/|%|\-\s'
        number_regexp = r'(?<![\w.])\d+(?:\.\d+)?(?:[eE][\+\-]?\d+)?(?!\w)'
        variable_regexp = r'(?<![\w<])(?:_|[A-Za-z])[A-Za-z0-9_]*'
        negation_regexp = r'(?<=^|(?<=P>)|(?<=\-)|(?<=\())\s*(?:\-<\d+E>)'

        names_to_values: dict[str, str] = {}
        operator_to_names: dict[str, str] = {}


        number_replaced = re.sub(
            number_regexp,
            lambda m: expression_match_indexator(
                m, "E", names_to_values),
            expr)

        variable_replaced = re.sub(
            variable_regexp,
            lambda m: expression_match_indexator(
                m, "E", names_to_values),
            number_replaced)

        operator_replaced = re.sub(
            operator_regexp,
            lambda m: expression_match_indexator(
                m, "P", operator_to_names),
            variable_replaced)

        negation_replaced = re.sub(
            negation_regexp,
            lambda m: expression_match_indexator(
                m, "E", names_to_values),
            operator_replaced)

        operator_replaced = re.sub(
            '-',
            lambda m: expression_match_indexator(
                m, "P", operator_to_names),
            negation_replaced)

        current_expression = re.sub(r'\s+', '', operator_replaced)

        operator_list: list[str] = ['']
        variable_list: list[str] = []
        re.sub(
            r'<\d+P>',
            lambda m: extract_operators(
                m, operator_to_names, operator_list),
            current_expression)
        operator_list.append('')
        re.sub(
            r'<\d+E>',
            lambda m: extract_operators(
                m, names_to_values, variable_list),
            current_expression)

        current_expression = bracket_collapse(
            current_expression,
            names_to_values, operator_to_names)
        if re.fullmatch(r'<\d+E>', current_expression):
            current_expression = names_to_values[current_expression]
            result = (
                current_expression,
                variable_list, operator_list)

    return result

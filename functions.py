import re


def expression_match_indexator(
        m: re.Match[str], variable_type:str,
        storage: dict[str, str])->str:
    next_index = len(storage)
    variable_name = f'<{next_index}{variable_type}>'
    variable_value = m.group(0).strip()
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


def bracket_collapse(
        current_expression: str,
        names_to_values: dict[str, str],
        operator_to_names: dict[str, str])->str:

    expression_pattern = re.compile(
        r'(?:\((<\d+E>)\))|(?:(<\d+E>)(<\d+P>)(<\d+E>))')

    old_expression = ''
    while old_expression != current_expression:
        old_expression = current_expression
        current_expression = re.sub(
            expression_pattern,
            lambda m: expression_collector(
                m, variable_storage=names_to_values,
                operator_storage=operator_to_names),
            current_expression)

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
    character_regexp = r'[\w ().*/+%-]*'
    
    if re.fullmatch(character_regexp, expr, re.ASCII):
        # can use <...> in replacement safely <> not in allowed characters
        operator_regexp = r'//|\*\*|\+|\*|/|%|\-\s'
        number_regexp = r'(?<![\w.])\d+(?:\.\d+)?(?:[eE][\+\-]?\d+)?(?!\w)'
        variable_regexp = r'(?<![\w<])(?:_|[A-Za-z])[A-Za-z0-9_]*'
        negation_regexp = r'(?<=^|(?<=P>)|(?<=\-)|(?<=\())\s*(?:\-<\d+E>)'

        names_to_values: dict[str, str] = {}
        operator_to_names: dict[str, str] = {}


        expr = re.sub(
            number_regexp,
            lambda m: expression_match_indexator(
                m, "E", names_to_values), expr)

        expr = re.sub(
            variable_regexp,
            lambda m: expression_match_indexator(
                m, "E", names_to_values), expr)

        expr = re.sub(
            operator_regexp,
            lambda m: expression_match_indexator(
                m, "P", operator_to_names), expr)

        expr = re.sub(
            negation_regexp,
            lambda m: expression_match_indexator(
                m, "E", names_to_values), expr)

        expr = re.sub(
            '-',
            lambda m: expression_match_indexator(
                m, "P", operator_to_names), expr)

        current_expression = re.sub(r'\s+', '', expr)

        operator_list = [''] +\
            [operator_to_names[o_name] for o_name in re.findall(
            r'<\d+P>', current_expression)] + ['']
        variable_list  = [names_to_values[v_name]
            for v_name in re.findall(r'<\d+E>', current_expression)]

        current_expression = bracket_collapse(
            current_expression,
            names_to_values, operator_to_names)
        if re.fullmatch(r'<\d+E>', current_expression):
            current_expression = names_to_values[current_expression]
            result = (
                current_expression,
                variable_list, operator_list)

    return result

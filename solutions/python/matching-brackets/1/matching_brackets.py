def is_paired(input_string: str) -> bool:
    stack_of_brackets = []
    try:
        for char in input_string:
            if char == "[" or char == "(" or char == "{":
                stack_of_brackets.append(char)
            if (
                char == ")"
                and stack_of_brackets.pop() != "("
                or char == "}"
                and stack_of_brackets.pop() != "{"
                or char == "]"
                and stack_of_brackets.pop() != "["
            ):
                return False
    except IndexError:
        return False
    return len(stack_of_brackets) == 0
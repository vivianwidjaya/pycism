def flatten(iterable):
    result = []
    stack = list(iterable)
    while stack:
        current = stack.pop(0)
        if current == None:
            continue
        if isinstance(current, list):
            stack = current + stack
        else:
            result.append(current)
    return result

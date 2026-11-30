def commands(binary_str):
    output = []
    if binary_str[-1] == "1":
        output.append("wink")
    if binary_str[-2] == "1":
        output.append("double blink")
    if binary_str[-3] == "1":
        output.append("close your eyes")
    if binary_str[-4] == "1":
        output.append("jump")
    if binary_str[-5] == "1":
        output = output[::-1]

    return output


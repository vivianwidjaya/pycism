def sum_of_multiples(limit, multiples):
    factors = set()
    for digit in multiples:
        if digit == 0:
            continue
        for num in range(digit, limit, digit):
            factors.add(num)
    return sum(factors)

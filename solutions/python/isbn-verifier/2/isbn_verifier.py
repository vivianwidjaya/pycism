def is_valid(isbn):
    isbn_cleaned = isbn.replace("-", "")
    isbn_array = list(isbn_cleaned)
    if len(isbn_array) != 10:
        return False
    if isbn_array[-1] == "X":
        isbn_array[-1] = "10"
    total = 0
    for index, digit_str in enumerate(isbn_array):
        if not digit_str.isdigit():
            return False
        digit_int = int(digit_str)
        total += digit_int * (10 - index)
    result = total % 11
    return result == 0

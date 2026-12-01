def find(search_list, value):
    search_list.sort()
    low_id = 0
    high_id = len(search_list) - 1
    while low_id <= high_id:
        mid_id = (low_id + high_id) // 2
        pointer = search_list[mid_id]
        if pointer == value:
            return mid_id
        elif pointer < value:
            low_id = mid_id + 1
        else:
            high_id = mid_id - 1
    raise ValueError("value not in array")
        
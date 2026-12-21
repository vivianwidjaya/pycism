def square_root(number):
    if number == 1:
        return 1
    low, high = 1, number//2
    answer = 1
    while low <= high:
        mid = (low+high)//2
        square = mid * mid
        if square == number:
            return mid
        elif square < number:
            answer = mid
            low = mid + 1
        else:
            high = mid - 1
    return answer
        

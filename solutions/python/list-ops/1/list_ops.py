def append(list1, list2):
    return list1 + list2


def concat(lists):
    result = []
    for i in lists:
        result += i
    return result

def filter(function, list):
    results = []
    for i in list:
        if function(i):
            results += [i]
    return results


def length(list):
    sum = 0
    for i in list:
        sum +=1
    return sum


def map(function, list):
    results = []
    for i in list:
        results += [function(i)]
    return results


def foldl(function, list, initial):
    acc = initial
    for i in list:
        acc = function(acc, i)
    return acc


def foldr(function, list, initial):
    reversed_list = reverse(list)
    return foldl(function, reversed_list, initial)


def reverse(list):
    return list[::-1]

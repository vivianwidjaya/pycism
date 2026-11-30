def find_anagrams(word, candidates):
    word_lst = []
    for w in word.lower():
        word_lst.append(w)
        word_lst.sort()

    result = []
    for candidate in candidates:
        if candidate.lower() == word.lower():
            continue
        char_lst = []
        for char in candidate.lower():
            char_lst.append(char)
            char_lst.sort()
        if word_lst == char_lst:
            result.append(candidate)
    return result

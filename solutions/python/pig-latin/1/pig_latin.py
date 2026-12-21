vowels = ["a", "e", "i", "o", "u"]
ender = "ay"
rule1 = ["xr", "yt"]
rule3 = "qu"
rule4 = "y"

def rule_1(text):
    return text + ender

def rule_2(text):
    for char in text:
        if char in vowels:
            splitter = text.split(char, 1)
            return char + splitter[1] + splitter[0] + ender

def rule_3(text):
    splitter = text.split(rule3, 1)
    return splitter[1] + splitter[0] + rule3 + ender

def rule_4(text):
    splitter = text.split(rule4, 1)
    return rule4 + splitter[1] + splitter[0] + ender

def translate_word(word):
    if word[0] in vowels or word[0:2] in rule1:
        return rule_1(word)
    elif rule3 in word:
        splitter = word.split(rule3, 1)
        if any(char in vowels for char in splitter[0]):
            return rule_2(word)
        else:
            return rule_3(word)
    elif any(char in vowels for char in word):
        return rule_2(word)
    elif rule4 in word:
        return rule_4(word)
    return word

def translate(text):
    return " ".join(translate_word(word) for word in text.split())
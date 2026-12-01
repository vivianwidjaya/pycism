def get_ordinal(num_ending):
    match num_ending:
        case 1:
            return "st"
        case 2:
            return "nd"
        case 3:
            return "rd"
        case _:
            return "th"
            
def get_ordinal_special():
    return "th"
        
def line_up(name, number):
    num_ending = number % 100
    if 10 < num_ending < 14:
        ordinal = get_ordinal_special()
    else:
        num_ending = number % 10
        ordinal = get_ordinal(num_ending)
    return f"{name}, you are the {number}{ordinal} customer we serve today. Thank you!"

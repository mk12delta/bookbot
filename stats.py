def word_count(text):
    words = text.split()
    result = len(words)
    return result

def char_count(text):
    text = text.lower()
    char_dict = {}
    for char in text:
        if char.isalpha():
            if char in char_dict:
                char_dict[char] += 1
            else:
                char_dict[char] = 1
    return char_dict

def char_report(char_dict):
    report = []
    for char, count in char_dict.items():
        report.append({"char": char, "num": count})
    return report

def sort_on(items):
    return items["num"]
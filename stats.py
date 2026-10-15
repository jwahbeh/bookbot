def get_num_words(text):
    words = text.split()
    return len(words)

def get_char(text):
    new_dict = {}
    text = text.lower()

    for char in text:
        if char in new_dict:
            new_dict[char] += 1
        else:
            new_dict[char] = 1

    return new_dict

def sort_on(pair: tuple[str, int]) -> int:
    return pair[1]

def chars_dict_to_sorted_list(chars_dict: dict[str, int]) -> list[tuple[str, int]]:
    result = []

    for char in chars_dict:
        result.append((char, chars_dict[char]))

    new_result = sorted(result, key=sort_on, reverse=True)

    return new_result
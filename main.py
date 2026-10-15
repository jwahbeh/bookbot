from stats import get_num_words, get_char, chars_dict_to_sorted_list
import sys

def get_book_text(path):
    with open(path) as f:
        file_content = f.read()
    return file_content

def print_report(book_path, word_count, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char, count in sorted_list:
        if char.isalpha():
            print(f"{char}: {count}")
    print("============= END ===============")



def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words =get_num_words(book_text)
    dict_chars = get_char(book_text)
    sorted_list = chars_dict_to_sorted_list(dict_chars)
    print_report(book_path, num_words, sorted_list)


main()
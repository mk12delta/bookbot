from stats import word_count
from stats import char_count
from stats import char_report
from stats import sort_on
import sys

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) == 1:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    else:
        get_book_text(sys.argv[1])

main()
words = word_count(get_book_text(sys.argv[1]))
characters = char_count(get_book_text(sys.argv[1]))    
report = char_report(characters)

print("============ BOOKBOT ============")
print('Analyzing book found at b')
print('----------- Word Count ----------')
print(f'Found {words} total words')
print('--------- Character Count -------')
report.sort(key=sort_on, reverse=True)
for item in report:
    char, num = item.values()
    print(f'{char}: {num}')
print('============= END ===============')
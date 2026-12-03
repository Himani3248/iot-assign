def filter_long_words(words, min_len):
    long_words = []
    for word in words:
        if len(word) > min_len:
            long_words.append(word)
    return long_words

n = int(input("Enter the number of words: "))
word_list = []

for i in range(n):
    w = input(f"Enter word {i + 1}: ")
    word_list.append(w)

length_limit = int(input("Enter the length threshold: "))

result = filter_long_words(word_list, length_limit)
print("\nOriginal words:", word_list)
print(f"Words longer than {length_limit}:", result)

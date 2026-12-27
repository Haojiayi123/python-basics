sentence = "the quick brown fox jumps over the lazy dog"
words = sentence.split(' ')
print(words)
print(len(words))


max_words = []
max_word = words[0]
for word in words:
    if len(word) >= len(max_word):
        max_word = word
for word in words:
    if len(word) == len(max_word):
        max_words.append(word)
print(max_words)


long_words = []
for word in words:
    if len(word) >= 4:
        long_words.append(word)
print(long_words)


for i in range(len(words)):
    words[i] = words[i].upper()
print(words)


print(' / '.join(words))



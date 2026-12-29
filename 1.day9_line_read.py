f = open('lines.txt', 'r')
words = []

for line in f:
    line = line.strip()
    words.append(line)
words = sorted(words, key = len, reverse=True)
for i in range(3):
    print(f'{len(words[i])}:{words[i]}')
f.close()
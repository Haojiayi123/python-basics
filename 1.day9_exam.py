f = open('lines.txt', 'r')
words = []
for line in f:
    line = line.strip()
    lines = line.split(' ')
    for word in lines:
        words.append(word)
counts = {}

for word in words:
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1
for word in counts:
    print(f'{word} : {counts[word]}')
f.close()

        
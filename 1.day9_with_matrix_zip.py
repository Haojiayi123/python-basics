# with open('lines.txt', 'r') as f:
#     lines = f.readlines()
#     words = []
#     for line in lines:
#         line = line.strip()
#         words.append(line)
#     words = sorted(words, key = len, reverse=True)
# for i in range(3):
#     print(f'{len(words[i])}:{words[i]}')

with open('lines.txt', 'r') as f:
    words = [line.strip() for line in f]
words = sorted(words, key = len, reverse=True)
for i in range(3):
    print(f'{len(words[i])}:{words[i]}')

m = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]
# 6
print(m[1][2])
print(len(m),end='\n\n\n')

for row in m:
    for x in row:
        print(x, end=' ')
    print('')
print('\n\n\n')

addrow = []
for row in m:
    sumnum = 0
    for x in row:
        sumnum += x
    addrow.append(sumnum)
print(addrow)
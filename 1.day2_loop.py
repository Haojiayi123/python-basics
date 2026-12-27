for i in range(1, 11):
    print(i)

for i in range(2, 11 ,2):    
        print(i)
for i in range(5, 0, -1):
    print(i)

total1 = 0
for i in range(1, 101):
    total1 = total1 + i
print(total1)

total2 = 0
y = 1
while y <= 100:
    total2 = total2 + y
    y = y + 1
print(total2)

for i in range(1, 21):
    if i % 3 == 0:
        continue
    else:
        print(i)

for i in range(1, 101):
    if i%3 == 0 and i%7 == 0:
        print(i)
        break

for i in range(3):
    for j in range(4):
        print('*', end=' ')
    print()
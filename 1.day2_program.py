arr = [66, 87, 98, 58, 45, 69, 88, 36]
s = 0
for i in arr:
    s = s + i
print(s)
avg = s / len(arr)
print(avg)


max = arr[0]
for i in arr:
    if i >= max:
        max = i
print(max)

target = 42
count = 0
num = 0
while num != target:
    num = int(input('猜一个数：'))
    if num <target:
        print('小了')
    elif num > target:
        print('大了')
    else:
        print('猜对了')
        count = count + 1
        break
    count = count + 1
print('你猜了', count, '次')
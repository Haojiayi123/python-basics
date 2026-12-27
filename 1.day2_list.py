arr = [90, 85 ,77]
print(arr)
print(arr[0])
print(arr[-1])
print(end = '\n')

arr.append(88)
print(arr)
last = arr.pop()
print(last)
print(arr)
print(end = '\n')


print(len(arr))
print(end = '\n')

#85 77
print(arr[1:3])
#90 85
print(arr[0:2])
#85 77
print(arr[-2:])
print(end = '\n')

for i in arr:
    print(i)
print(end = '\n')

for i in range(len(arr)):
    print(i, '号：', arr[i])

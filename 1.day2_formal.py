for i in range(1,101):
    if i%3 == 0 and i%5 != 0:
        print(i)

for i in range(1,10):
    for j in range(1,10):
        if i < j:
            continue
        print(j, "*", i, '=', i*j, end=' ')
    print()

arr = [66, 87, 98, 58, 45, 69, 88, 36]
minscore = arr[0]
maxscore = arr[0]
sumscore = 0
for i in arr:
    sumscore += i
    if i > maxscore:
        maxscore = i
    if i < minscore:
        minscore = i
avgscore = sumscore / len(arr)
print(minscore, maxscore,avgscore)

strPhrase = input("请输入一个词：")
for i in range(len(strPhrase)):
    if strPhrase[i] != strPhrase[-i-1] and i <= len(strPhrase)//2:
        print("不是回文")
        break
else:
    print("是回文")

# if strPhrase == strPhrase[::-1]:
#     print("是回文")
# else:
#     print("不是回文")

scores = [88, 45, 92, 59, 73, 60, 31, 77]
count = 0
Pass = []
for i in scores:
    if i >= 60:
        Pass.append(i)
        count += 1
print(Pass)
print(count)
def safe_divide(a, b):
    if b == 0:
        raise ValueError('除数不能为 0')
    return a / b
try:
    print(safe_divide(10, 0))
except ValueError as e:
    print(e)
try:
    print(safe_divide(10, 1))
except ValueError as e:
    print(e)





class Dog:
    def __init__(self, name, tricks):
        self.name = name
        self.tricks = tricks
    def learn(self, t):
        self.tricks.append(t)
        print(f'{self.name}学会了{t}')
dog1 = Dog('旺财', [])
dog1.learn('看门')
dog2 = Dog('小黄', [])
dog2.learn('拉雪橇')





with open('lines.txt', 'r') as f:
    words1 = []
    for line in f:
        line = line.strip()
        words1.append(line)
    words1 = sorted(words1, key = len)
    for i in range(3):
        print(f'{len(words1[i])}:{words1[i]}')




with open('lines.txt', 'r') as f:
    words2 = []
    counts = {}
    for line in f:
        line = line.strip()
        lines = line.split()
        for word in lines:
            words2.append(word)
    print(words2.count('the'))



names = ['hao', 'li', 'wang']
scores = [88, 92, 79, 61]   
for pair in zip(names, scores):
    print(pair[0], pair[1])



s = sorted([3, 1, 2])
print(s)
p = print('hi')
print(p)
q = s.append(4)
print(q)




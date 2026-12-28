class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    def show(self):
        print(f'{self.name} : {self.score}')

    def add_score(self,n):
        self.score += n
chen = Student('chen', 90)
zeng = Student('zeng', 80)
chen.show()
zeng.show()
chen.add_score(5)
chen.add_score(5)
chen.show()


class Counter:
    def __init__(self):
        self.count = 0
    def click(self):
        self.count += 1
    def get(self):
        return self.count
counter = Counter()
for i in range(3):
    counter.click()
    print(counter.get())


class SafeList:
    def __init__(self, arr):
        self.arr = arr
    def get(self, i):
        if i >= len(self.arr):
            raise IndexError('下标越界')
        return self.arr[i]
try:
    SafeList([1, 2, 3]).get(4)
except IndexError as e:
    print('下标越界', e)

print(SafeList([1, 2, 3]).get(1))

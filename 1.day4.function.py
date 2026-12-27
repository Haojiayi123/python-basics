def add(a, b):
    return a + b
c = add(1, 2)
d = add(3, 4)
print(c, d)


def find_max(nums):
    max_num = nums[0]
    for num in nums:
        if max_num < num:
            max_num = num
    return max_num
max_num = find_max([12, 5, 8, 20, 3])
print(max_num)

def count_a(s):
    return s.count('a')
    

def power(n, p = 2):
    return n ** p
a = power(2)
print(a)
b = power(2, 3)
print(b)



def intro(name, city):
    print(f'我叫{name}，我来自{city}')
intro('小王', '上海')
intro(city='上海', name='小王')


def pick_even(nums):
    return [n for n in nums if n % 2 == 0]

try:
    f = open('不存在的文件.txt', 'r')
except FileNotFoundError as e:
    print('文件不存在', e)
try:
    int('abc')
except ValueError:
    print('数据类型错误')
try:
    [1, 2, 3][5]
    b = 10/0
except IndexError:
    print('下标越界')
except ZeroDivisionError:
    print('除数不能为0')
print('程序继续执行')

def get_item(arr, i):    
        if i >= len(arr):
            raise IndexError('下标越界')
        return arr[i]
try:
    get_item([1, 2, 3], 5)
except IndexError as e:
    print('下标越界', e)
try:
    get_item([1, 2, 3], 3)
except Exception as e:
    print('程序异常', e)
print(get_item([1, 2, 3], 1))
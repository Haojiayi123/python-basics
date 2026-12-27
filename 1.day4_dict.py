menu = {'汉堡': 15, '可乐': 5, '薯条': 8}
print(menu['可乐'])

menu['鸡腿'] = 12
print(menu)

menu['可乐'] = 6
print(menu)

if '冰淇淋' in menu:
    print(menu['冰淇淋'])
else:
    print('没有这道菜')

print(f'共{len(menu)}道菜')

for key in menu:
    print(f'{key}: {menu[key]}')

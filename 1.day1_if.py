num1 = int(input('请输入数字1：'))
if num1 > 0:
    print('数字1是正数')
elif num1 < 0:
    print('数字1是负数')
else:
    print('数字1是0')



num2 = int(input('请输入数字2：'))
if num2%2 == 0:
    print('数字2是偶数')
else:
    print('数字2是奇数')



num3 = int(input('请输入数字3：'))
num4 = int(input('请输入数字4：'))
if num3 >= num4:
    print(num3)
else:
    print(num4)



password = input('请输入密码：')
if password == '123456':
    print('登陆成功')
else:
    print('密码错误')


high = float(input('请输入身高：(米)'))
weight = float(input('请输入体重：(千克)'))
bmi = weight/(high**2)
if bmi < 18.5:
    print('过轻')
elif bmi < 24:
    print('正常')
else:
    print('偏重')

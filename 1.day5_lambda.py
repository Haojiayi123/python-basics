def square(n):
    return n*n
print(square(2))
print((lambda n : n*n)(2))


#预测：12
print((lambda a, b : a * b )(3, 4))

words = ['python', 'code', 'ai', 'list', 'function', 'loop']
print(max(words , key = len))
print(min(words , key = len))


#预测：cherry
print(max(['apple', 'banana', 'cherry'] , key = lambda w: w[-1]))
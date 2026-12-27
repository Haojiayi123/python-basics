nums = [12, 5, 8, 20, 3, 17, 9]
words = ['python', 'code', 'ai', 'list']
new_nums_1 = [n * 2 for n in nums]
print(new_nums_1)

new_nums_2 = [n for n in nums if n % 2 == 0]
print(new_nums_2)

new_nums_3 = [n ** 2 for n in nums if n > 10]
print(new_nums_3)

new_words_1 = [w.upper() for w in words]
print(new_words_1)

new_words_2 = [w.upper() for w in words if len(w) >= 3]
print(new_words_2)
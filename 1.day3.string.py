s = 'hello'
s ='H' + s[1::]
print(s)

w= ' Python '
w1 = w.strip()
print(w1)
print(len(w), len(w1))

msg = 'i love python'
msg1 = msg.upper()
print(msg1)
msg2 = msg1.replace('PYTHON', 'AI')
print(msg2)

sentence = 'the quick brown fox'
words = sentence.split(' ')
print(words)
print(len(words))

parts = ['2026', '12', '23']
date = '-'.join(parts)
print(date)

s = 'banana'
print('na' in s)
print(s.count('na'))
print(s.find('x'))


name = 'jake'
score = 88
print(f'{name}的分数是{score}')

avg = 87.4567
print(f'{avg:.2f}')
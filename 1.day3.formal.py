sentence = input('请输入一句英文句子：')
sentence = sentence.strip()
print(sentence)
words = sentence.split(' ')
print(f'共{len(words)}个单词')
sentence1 = sentence.upper()
print(sentence1)
seek = input('请输入要查找的单词：')
# if seek in sentence:
#     print(f'{seek}在句子中出现了{sentence.count(seek)}次')
# else:
#     print(f'{seek}在句子中没有出现')
if sentence.find(seek) != -1:
    print(f'{seek}在句子中出现{sentence.count(seek)}次')
else:
    print(f'{seek}不在句子中')
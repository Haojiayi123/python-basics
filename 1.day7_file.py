f = open('story.txt', 'r')
test1 = f.read()
print(test1)
f.close()

f2 = open('story.txt', 'r')
test2 = f2.read(1)
print(test2)
f2.close()

f3 = open('story.txt', 'w')
test3 = f3.write('覆盖成功\n')
f3.close()

f4 = open('story.txt', 'a')
test4 = f4.write('追加成功\n')
f4.close()

f5 = open('story.txt', 'w')
test5 = f5.write('今天学习了文件操作\n程序关了内容还在\n硬盘比内存可靠\n明天继续学习\n记录完毕')
f5.close()








docs = ("  report.pdf ", "notes.txt", "photo.PNG", " avatar.jpg ")
clean = []
docs = list(docs)
for i in range(len(docs)):
    docs[i] = docs[i].strip()
    clean.append(docs[i])
print(clean)

has_a = []
for i in range(len(clean)):
    if 'a' in clean[i]:
        has_a.append(clean[i])
print(f'{len(has_a)}个文件名带a')

for i in range(len(clean)):
    if clean[i].count('.PNG') > 0:
        clean[i] = clean[i].replace('.PNG', '.png')
print(clean)

# for i in range(len(clean)):
#     if i  < len(clean) - 1:
#         print(clean[i], end='|')
#     else:
#         print(clean[i])
print(' | '.join(clean))
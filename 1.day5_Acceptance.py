text = 'the quick brown fox jumps over the lazy dog the fox'
def count_words(test):
    count = {}
    words = test.split(' ')
    for word in words:
        if word in count:
            count[word] += 1   
        else:
            count[word] = 1     
    return count
def show_counts(counts):
    for word in counts:            
        print(f'{word} : {counts[word]}')   

# show_counts = lambda counts: [print(f'{word} : {counts[word]}') for word in counts]
counts = count_words(text)
show_counts(counts)


print(max(counts , key = lambda word: counts[word]))


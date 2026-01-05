print("Вхідні дані:")
n = int(input())
words_count = {}
for _ in range(n):
    words = input().split()
    for word in words:
        if word in words_count:
            words_count[word] += 1
        else:
            words_count[word] = 1
max_count = max(words_count.values())
candidates = []
for word, count in words_count.items():
    if count == max_count:
        candidates.append(word)
print("Вихідні дані:")
print(min(candidates))

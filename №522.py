print("Введите строку:")
s = input().strip()
freq = {}
for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1
print("Результат:")
for ch in freq:
    print(ch, freq[ch])
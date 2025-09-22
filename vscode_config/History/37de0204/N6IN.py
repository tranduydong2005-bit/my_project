n = int(input().strip())
words = []
for _ in range(n):
    words.append(input().strip())

results = []
for word in words:
    if len(word) > 10:
        abbreviated = word[0] + str(len(word) - 2) + word[-1]
        results.append(abbreviated)
    else:
        results.append(word)
for res in results:
    print(res)
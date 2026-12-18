text = """hi
hi
what is your name
my name is bond
james bond
my name is damme
van damme
claude van damme
jean claude van damme"""

with open("input792.txt", "w", encoding="utf-8") as file:
    file.write(text)

with open("input792.txt", "r", encoding="utf-8") as file:
    words = file.read().split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

items = [(-count, word) for word, count in counts.items()]
items.sort()

for _, word in items:
    print(word)

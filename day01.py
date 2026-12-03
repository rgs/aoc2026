#!python

with open("input.txt", "r", encoding="utf-8") as file:
    contents = file.read()
    items = contents.split("\n")
counts: dict[int, int] = {}
for item in filter(None, items):
    id = int(item)
    if counts.get(id) == None:
        counts[id] = 0
    counts[id] += 1
top = sorted(counts.keys(), key=lambda x: counts[x], reverse=True)
print(top[0] * top[1] * top[2])
print(top[-1] * top[-2] * top[-3])

#!python

with open("input.txt", "r") as file:
    lines = [l for l in file.read().split("\n") if l != ""]

# assuming input is a square
size = len(lines)

def tree(x, y):
    if x < 0 or y < 0 or x >= size or y >= size:
        return False
    return lines[x][y] == '#'

def square(x, y, dx, dy):
    return tree(x, y) and tree(x + dx, y + dy) and tree(x + dx + dy, y + dy - dx) and tree(x + dy, y - dx)

num_squares = 0
for x in range(size - 1):
    for y in range(size - 1):
        for a in range(size):
            for b in range(1, size):
                if square(x, y, a, b):
                    num_squares += 1

print(num_squares)

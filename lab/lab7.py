maze = [
    [0, 0, 1],
    [0, 0, 0],
    [1, 0, 0]
]

start = (0, 0)
end = (2, 2)
moves = ["right", "down", "down", "right"]

x, y = start
valid = True

for move in moves:
    if move == "up":
        x -= 1
    elif move == "down":
        x += 1
    elif move == "left":
        y -= 1
    elif move == "right":
        y += 1

    if x < 0 or y < 0 or x >= 3 or y >= 3 or maze[x][y] == 1:
        valid = False
        break

if valid and (x, y) == end:
    print("\nMaze path is VALID")
else:
    print("\nMaze path is INVALID")
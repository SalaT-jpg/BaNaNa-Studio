grid = [
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
]

brush = "dot"  # dot, line, box, eraser

while True:
    # Вывод сетки
    row = 0
    while row < len(grid):
        print(row, " ".join(grid[row]))
        row = row + 1

    print("Кисть сейчас:", brush)
    print("Команды: 1-точка, 2-линия вправо, 3-квадрат 2x2, 4-ластик, draw, exit")
    cmd = input("Введи команду: ")

    if cmd == "exit":
        break
    elif cmd == "1":
        brush = "dot"
    elif cmd == "2":
        brush = "line"
    elif cmd == "3":
        brush = "box"
    elif cmd == "4":
        brush = "eraser"
    elif cmd == "draw":
        x = int(input("x (0-9): "))
        y = int(input("y (0-4): "))

        # Выбор кисти через if / elif
        if brush == "dot":
            grid[y][x] = "#"
        elif brush == "line":
            grid[y][x] = "-"
            if x + 1 < 10:
                grid[y][x + 1] = "-"
            if x + 2 < 10:
                grid[y][x + 2] = "-"
        elif brush == "box":
            grid[y][x] = "@"
            if x + 1 < 10:
                grid[y][x + 1] = "@"
            if y + 1 < 5:
                grid[y + 1][x] = "@"
            if x + 1 < 10 and y + 1 < 5:
                grid[y + 1][x + 1] = "@"
        elif brush == "eraser":
            grid[y][x] = "."
    else:
        print("Неизвестная команда")
import tkinter as tk

root = tk.Tk()
root.title("Banana Studio — Paint Prototype")
root.geometry("360x120")

info = tk.Label(
    root,
    text="Окно открыто. Команды вводятся в консоли:\n1, 2, 3, 4, draw, exit",
    padx=16,
    pady=16,
)
info.pack()

root.update()

grid = [
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
]

brush = "dot"  # dot, big_dot, star, eraser

while True:
    row = 0
    while row < len(grid):
        print(row, " ".join(grid[row]))
        row = row + 1

    print("Кисть:", brush)
    print("1 - точка (#), 2 - жирная точка (O), 3 - звёздочка (*), 4 - стереть (.), draw, exit")
    cmd = input("Команда: ")

    if cmd == "exit":
        break
    elif cmd == "1":
        brush = "dot"
    elif cmd == "2":
        brush = "big_dot"
    elif cmd == "3":
        brush = "star"
    elif cmd == "4":
        brush = "eraser"
    elif cmd == "draw":
        x = int(input("x (0-9): "))
        y = int(input("y (0-4): "))

        if 0 <= x < 10 and 0 <= y < 5:
            # Выбор кисти через if / elif
            if brush == "dot":
                grid[y][x] = "#"
            elif brush == "big_dot":
                grid[y][x] = "O"
            elif brush == "star":
                grid[y][x] = "*"
            elif brush == "eraser":
                grid[y][x] = "."
        else:
            print("Координаты вне сетки")
    else:
        print("Неизвестная команда")

    try:
        info.config(text=f"Текущая кисть: {brush}\nКоманда: {cmd}")
        root.update()
    except tk.TclError:
        break

try:
    root.destroy()
except tk.TclError:
    pass

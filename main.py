import tkinter as tk
from params import * # type: ignore
from snake import Snake # type: ignore


root = tk.Tk()

root.resizable(False, False)
root.title('Snake Game')

board = tk.Canvas(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BG_COLOR) # type: ignore
board.pack()

# On créé et affiche le serpent
snake = Snake(board)

root.bind('<Left>', lambda e: snake.move("left"))
root.bind('<Right>', lambda e: snake.move("right"))
root.bind('<Up>', lambda e: snake.move("up"))
root.bind('<Down>', lambda e: snake.move("down"))

root.mainloop()
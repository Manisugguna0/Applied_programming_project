# main.py
import tkinter as tk
from canvas_board import CanvasBoard
from ui.toolbar import Toolbar
from config import APP_TITLE

def main():
    root = tk.Tk()
    root.title(APP_TITLE)

    board = CanvasBoard(root)
    Toolbar(root, board)

    root.mainloop()

if __name__ == "__main__":
    main()

# canvas_board.py
import tkinter as tk
from tools.line_tool import LineTool
from config import CANVAS_BG_COLOR, CANVAS_WIDTH, CANVAS_HEIGHT

class CanvasBoard:
    def __init__(self, root):
        self.canvas = tk.Canvas(
            root,
            bg=CANVAS_BG_COLOR,
            width=CANVAS_WIDTH,
            height=CANVAS_HEIGHT
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.current_tool = LineTool(self.canvas)

        self.canvas.bind("<Button-1>", self.mouse_down)
        self.canvas.bind("<B1-Motion>", self.mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self.mouse_up)

    def set_tool(self, tool):
        self.current_tool = tool

    def mouse_down(self, event):
        self.current_tool.on_mouse_down(event)

    def mouse_drag(self, event):
        self.current_tool.on_mouse_drag(event)

    def mouse_up(self, event):
        self.current_tool.on_mouse_up(event)

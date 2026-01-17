import tkinter as tk
from tkinter import colorchooser

from tools.line_tool import LineTool
from tools.rectangle_tool import RectangleTool
from tools.oval_tool import OvalTool


class Toolbar:
    def __init__(self, root, board):
        self.board = board

        self.outline_color = "black"
        self.fill_color = ""

        frame = tk.Frame(root, bg="#eeeeee")
        frame.pack(side=tk.TOP, fill=tk.X)

        tk.Button(
            frame,
            text="Outline Color",
            command=self.choose_outline_color
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame,
            text="Fill Color",
            command=self.choose_fill_color
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame,
            text="Line",
            command=lambda: self.board.set_tool(
                LineTool(
                    board.canvas,
                    outline_color=self.outline_color
                )
            )
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame,
            text="Rectangle",
            command=lambda: self.board.set_tool(
                RectangleTool(
                    board.canvas,
                    outline_color=self.outline_color,
                    fill_color=self.fill_color
                )
            )
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame,
            text="Oval",
            command=lambda: self.board.set_tool(
                OvalTool(
                    board.canvas,
                    outline_color=self.outline_color,
                    fill_color=self.fill_color
                )
            )
        ).pack(side=tk.LEFT, padx=5)

    def choose_outline_color(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.outline_color = color

    def choose_fill_color(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.fill_color = color

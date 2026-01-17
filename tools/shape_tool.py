from abc import ABC, abstractmethod


class ShapeTool(ABC):
    def __init__(
        self,
        canvas,
        outline_color="black",
        fill_color="",
        width=2
    ):
        self.canvas = canvas
        self.outline_color = outline_color
        self.fill_color = fill_color
        self.width = width

        self.start_x = None
        self.start_y = None
        self.temp_shape = None

    def on_mouse_down(self, event):
        self.start_x = event.x
        self.start_y = event.y

    @abstractmethod
    def on_mouse_drag(self, event):
        pass

    @abstractmethod
    def on_mouse_up(self, event):
        pass

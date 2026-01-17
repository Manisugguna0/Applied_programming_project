from tools.shape_tool import ShapeTool


class RectangleTool(ShapeTool):
    def on_mouse_drag(self, event):
        if self.temp_shape:
            self.canvas.delete(self.temp_shape)

        self.temp_shape = self.canvas.create_rectangle(
            self.start_x,
            self.start_y,
            event.x,
            event.y,
            outline=self.outline_color,
            fill=self.fill_color,
            width=self.width
        )

    def on_mouse_up(self, event):
        self.temp_shape = None

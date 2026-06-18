import math
from PIL import ImageDraw
from tools.base_tool import BaseTool
from commands.pixel_command import PixelCommand
 
 
class BrushTool(BaseTool):
 
    def __init__(self):
        self.color = (0, 0, 0, 255) 
        self.size = 10            
        self._drawing = False
        self._before_snapshot = None
        self._last_pos = None
 
 
    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        self._drawing = True
        self._before_snapshot = layer.snapshot()
        self._last_pos = (x, y)
        self._draw_circle(layer, x, y)
        doc_controller.notify_change()
 
    def on_mouse_move(self, x, y, button, layer, doc_controller):
        if not self._drawing:
            return
        self._draw_line(layer, self._last_pos, (x, y))
        self._last_pos = (x, y)
        doc_controller.notify_change()
 
    def on_mouse_release(self, x, y, button, layer, doc_controller):
        if not self._drawing:
            return
        self._drawing = False
        after_snapshot = layer.snapshot()
        command = PixelCommand(
            layer,
            self._before_snapshot,
            after_snapshot,
            name="Paint"
        )
        doc_controller.push_command(command)
        self._before_snapshot = None
        self._last_pos = None
 
 
    def _draw_circle(self, layer, x, y):
        draw = ImageDraw.Draw(layer.image)
        if self.size <= 1:
            draw.point([x, y], fill=self.color)
            return
        radius = self.size // 2
        x0 = x - radius
        y0 = y - radius
        x1 = x + radius
        y1 = y + radius
        draw.ellipse([x0, y0, x1, y1], fill=self.color)
 
    def _draw_line(self, layer, start, end):
        x0, y0 = start
        x1, y1 = end
        distance = math.hypot(x1 - x0, y1 - y0)
        steps = max(1, int(distance))
 
        for i in range(steps + 1):
            t = i / steps
            x = int(x0 + (x1 - x0) * t)
            y = int(y0 + (y1 - y0) * t)
            self._draw_circle(layer, x, y)
 
 
    def on_deactivate(self):
        self._drawing = False
        self._before_snapshot = None
        self._last_pos = None

from PIL import Image, ImageDraw
from tools.base_tool import BaseTool
from commands.pixel_command import PixelCommand
 
RECT     = "rectangle"
ELLIPSE  = "ellipse"
LINE     = "line"
TRIANGLE = "triangle"
 
 
class ShapeTool(BaseTool):
 
    def __init__(self):
        self.shape = RECT         
        self.fill_color = None         
        self.stroke_color = (0, 0, 0, 255)
        self.stroke_width = 2            
        self.filled = False        
 
        self._drawing = False
        self._start = None
        self._before_snapshot = None
        self._base_snapshot = None      

 
    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        self._drawing = True
        self._start = (x, y)
        self._before_snapshot = layer.snapshot()
        self._base_snapshot = layer.snapshot()
 
    def on_mouse_move(self, x, y, button, layer, doc_controller):
        if not self._drawing:
            return
        layer.image = self._base_snapshot.copy()
        self._draw_shape(layer, self._start, (x, y))
        doc_controller.notify_change()
 
    def on_mouse_release(self, x, y, button, layer, doc_controller):
        if not self._drawing:
            return
        self._drawing = False
        layer.image = self._base_snapshot.copy()
        self._draw_shape(layer, self._start, (x, y))
        after = layer.snapshot()
        command = PixelCommand(layer, self._before_snapshot, after, name=f"Shape ({self.shape})")
        doc_controller.push_command(command)
        self._before_snapshot = None
        self._base_snapshot = None
        self._start = None
 
 
    def _draw_shape(self, layer, start, end):
        draw = ImageDraw.Draw(layer.image)
        x0, y0 = start
        x1, y1 = end

        fill   = self.fill_color if self.filled else None
        stroke = self.stroke_color if self.stroke_width > 0 else None
        width  = self.stroke_width if stroke else 1

        if self.shape == RECT:
            bx0, bx1 = min(x0, x1), max(x0, x1)
            by0, by1 = min(y0, y1), max(y0, y1)
            draw.rectangle([bx0, by0, bx1, by1], fill=fill, outline=stroke, width=width)

        elif self.shape == ELLIPSE:
            bx0, bx1 = min(x0, x1), max(x0, x1)
            by0, by1 = min(y0, y1), max(y0, y1)
            draw.ellipse([bx0, by0, bx1, by1], fill=fill, outline=stroke, width=width)

        elif self.shape == LINE:
            stroke_color = self.stroke_color if self.stroke_color else (0, 0, 0, 255)
            draw.line([x0, y0, x1, y1], fill=stroke_color, width=width)

        elif self.shape == TRIANGLE:
            bx0, bx1 = min(x0, x1), max(x0, x1)
            by0, by1 = min(y0, y1), max(y0, y1)
            mid_x = (bx0 + bx1) // 2
            points = [(mid_x, by0), (bx0, by1), (bx1, by1)]
            draw.polygon(points, fill=fill, outline=stroke)
 
 
    def on_deactivate(self):
        self._drawing = False
        self._start = None
        self._before_snapshot = None
        self._base_snapshot = None

from PIL import ImageDraw, Image
from tools.base_tool import BaseTool
from commands.pixel_command import PixelCommand
 
 
class FillTool(BaseTool):
 
    def __init__(self):
        self.color = (0, 0, 0, 255)
        self.tolerance = 32 
 
    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        
        if not (0 <= x < layer.image.width and 0 <= y < layer.image.height):
            return
 
        before = layer.snapshot()
        self._flood_fill(layer, x, y)
        after = layer.snapshot()
 
        command = PixelCommand(layer, before, after, name="Fill")
        doc_controller.push_command(command)
 
    def _flood_fill(self, layer, x, y):
        target_color = layer.image.getpixel((x, y))
        
        if self._colors_similar(target_color, self.color):
            return
        ImageDraw.floodfill(layer.image, (x, y), self.color, thresh=self.tolerance)
 
    def _colors_similar(self, a, b):
        return all(abs(int(a[i]) - int(b[i])) <= self.tolerance for i in range(4))

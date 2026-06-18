from PIL import ImageDraw, ImageFont
from tools.base_tool import BaseTool
from commands.layer_command import LayerCommand
from models.Layer import Layer
 
 
class TextTool(BaseTool):
 
    def __init__(self):
        self.color = (0, 0, 0, 255)
        self.font_path = None 
        self.font_size = 24
        self.on_text_requested = None  
 
    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        if self.on_text_requested:
            self.on_text_requested(x, y, layer, doc_controller)
 
    def place_text(self, x, y, text, color, font_path, font_size, layer, doc_controller):
        if not text:
            return
 
        self.color     = color
        self.font_path = font_path
        self.font_size = font_size
 
        doc   = doc_controller.document
        stack = doc.layer_stack

        new_layer = Layer(doc.width, doc.height, name="Text")
        self._draw_text(new_layer, x, y, text, color, font_path, font_size)
 
        active_index = stack.index_of(stack.active_layer.id)
        insert_index = active_index + 1
 
        command = LayerCommand(stack, new_layer, insert_index, action="add")
        doc_controller.push_command(command)
 
    def _draw_text(self, layer, x, y, text, color, font_path, font_size):
        draw = ImageDraw.Draw(layer.image)
        try:
            if font_path:
                font = ImageFont.truetype(font_path, font_size)
            else:
                font = ImageFont.load_default()
        except Exception:
            font = ImageFont.load_default()
        draw.text((x, y), text, fill=color, font=font)

from tools.base_tool import BaseTool
from commands.transform_command import TransformCommand
 
 
class MoveTool(BaseTool):
 
    def __init__(self):
        self._dragging = False
        self._drag_start = None   
        self._original_position = None
        self._before_image = None  
 
    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        self._dragging = True
        self._drag_start = (x, y)
        self._original_position = layer.position
        self._before_image = layer.snapshot()
 
    def on_mouse_move(self, x, y, button, layer, doc_controller):
        if not self._dragging:
            return
        dx = x - self._drag_start[0]
        dy = y - self._drag_start[1]
        ox, oy = self._original_position
        layer.position = (ox + dx, oy + dy)
        doc_controller.notify_change()
 
    def on_mouse_release(self, x, y, button, layer, doc_controller):
        if not self._dragging:
            return
        self._dragging = False
 
        # only push a command if position actually changed
        if layer.position == self._original_position:
            self._before_image = None
            return
 
        command = TransformCommand(
            layer,
            self._before_image, self._original_position,
            layer.snapshot(), layer.position,
            name="Move"
        )
        doc_controller.push_command(command)
        self._before_image = None
 
    def on_deactivate(self):
        self._dragging = False
        self._drag_start = None
        self._original_position = None
        self._before_image = None

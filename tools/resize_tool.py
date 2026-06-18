from PIL import Image
from tools.base_tool import BaseTool
from commands.transform_command import TransformCommand


SCALE_SPEED = 0.005 


class ResizeTool(BaseTool):

    def __init__(self, transform_controller):
        self.transform_controller = transform_controller
        self._dragging = False
        self._drag_start_y = None
        self._before_image = None
        self._before_pos = None
        self._origin_image = None
        self._origin_pos = None

    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        self._dragging     = True
        self._drag_start_y = y
        self._before_image = layer.snapshot()
        self._before_pos   = layer.position
        self._origin_image = layer.snapshot()
        self._origin_pos   = layer.position

    def on_mouse_move(self, x, y, button, layer, doc_controller):
        if not self._dragging:
            return

        dy    = self._drag_start_y - y
        scale = max(0.01, 1.0 + dy * SCALE_SPEED)

        ow = self._origin_image.width
        oh = self._origin_image.height
        new_w = max(1, int(ow * scale))
        new_h = max(1, int(oh * scale))

        ox, oy = self._origin_pos
        cx = ox + ow / 2
        cy = oy + oh / 2

        new_image = self._origin_image.resize((new_w, new_h), Image.LANCZOS)
        new_pos   = (int(cx - new_w / 2), int(cy - new_h / 2))

        layer.image    = new_image
        layer.position = new_pos
        doc_controller.notify_change()

    def on_mouse_release(self, x, y, button, layer, doc_controller):
        if not self._dragging:
            return
        self._dragging = False

        self.transform_controller.commit(
            layer,
            self._before_image, self._before_pos,
            layer.snapshot(), layer.position,
            name="Resize"
        )

    def on_deactivate(self):
        self._dragging = False
        self._drag_start_y = None
        self._before_image = None
        self._before_pos = None
        self._origin_image = None
        self._origin_pos = None
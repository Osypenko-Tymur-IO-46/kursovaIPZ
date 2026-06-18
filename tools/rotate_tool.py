from PIL import Image
from tools.base_tool import BaseTool
from commands.transform_command import TransformCommand


ROTATE_SPEED = 0.5 


class RotateTool(BaseTool):

    def __init__(self, transform_controller):
        self.transform_controller = transform_controller
        self._dragging = False
        self._drag_start_x = None
        self._before_image = None
        self._before_pos = None
        self._origin_image = None
        self._origin_pos = None

    def on_mouse_press(self, x, y, button, layer, doc_controller):
        if button != 1:
            return
        self._dragging     = True
        self._drag_start_x = x
        self._before_image = layer.snapshot()
        self._before_pos   = layer.position
        self._origin_image = layer.snapshot()
        self._origin_pos   = layer.position

    def on_mouse_move(self, x, y, button, layer, doc_controller):
        if not self._dragging:
            return

        dx    = x - self._drag_start_x
        angle = dx * ROTATE_SPEED

        ow = self._origin_image.width
        oh = self._origin_image.height
        ox, oy = self._origin_pos
        cx = ox + ow / 2
        cy = oy + oh / 2

        rotated = self._origin_image.rotate(-angle, expand=True, resample=Image.BICUBIC)

        new_pos = (int(cx - rotated.width / 2), int(cy - rotated.height / 2))

        layer.image    = rotated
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
            name="Rotate"
        )

    def on_deactivate(self):
        self._dragging = False
        self._drag_start_x = None
        self._before_image = None
        self._before_pos = None
        self._origin_image = None
        self._origin_pos = None
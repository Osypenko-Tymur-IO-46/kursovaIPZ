from PyQt5.QtWidgets import QWidget, QVBoxLayout, QToolButton, QButtonGroup
from PyQt5.QtCore import Qt

from controllers.transform_controller import TransformController
from tools.brush_tool import BrushTool
from tools.eraser_tool import EraserTool
from tools.fill_tool import FillTool
from tools.shape_tool import ShapeTool
from tools.text_tool import TextTool
from tools.move_tool import MoveTool
from tools.resize_tool import ResizeTool
from tools.rotate_tool import RotateTool


class Toolbar(QWidget):

    def __init__(self, canvas_controller, doc_controller, parent=None):
        super().__init__(parent)
        self.canvas_controller = canvas_controller
        self.doc_controller = doc_controller

        transform_controller = TransformController(doc_controller)

        self.brush_tool  = BrushTool()
        self.eraser_tool = EraserTool()
        self.fill_tool   = FillTool()
        self.shape_tool  = ShapeTool()
        self.text_tool   = TextTool()
        self.move_tool   = MoveTool()
        self.resize_tool = ResizeTool(transform_controller)
        self.rotate_tool = RotateTool(transform_controller)

        self.text_tool.on_text_requested = self._on_text_requested

        self._build_ui()

        self._buttons["brush"].setChecked(True)
        self.canvas_controller.set_tool(self.brush_tool)

    # ------------------------------------------------------------------
    # UI
    # ------------------------------------------------------------------

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(4)
        layout.setAlignment(Qt.AlignTop)

        self._button_group = QButtonGroup(self)
        self._button_group.setExclusive(True)
        self._buttons = {}

        tools = [
            ("brush",  "B", "Brush",  self.brush_tool),
            ("eraser", "E", "Eraser", self.eraser_tool),
            ("fill",   "F", "Fill",   self.fill_tool),
            ("shape",  "S", "Shape",  self.shape_tool),
            ("text",   "T", "Text",   self.text_tool),
            ("move",   "M", "Move",   self.move_tool),
            ("resize", "R", "Resize", self.resize_tool),
            ("rotate", "Q", "Rotate", self.rotate_tool),
        ]

        for key, label, tooltip, tool in tools:
            btn = QToolButton()
            btn.setText(label)
            btn.setToolTip(tooltip)
            btn.setCheckable(True)
            btn.setFixedSize(36, 36)
            btn.setStyleSheet(self._button_style())
            btn.clicked.connect(lambda checked, t=tool: self.canvas_controller.set_tool(t))
            self._button_group.addButton(btn)
            self._buttons[key] = btn
            layout.addWidget(btn)

        self.setFixedWidth(44)

    def _button_style(self):
        return """
            QToolButton {
                font-weight: bold;
                font-size: 14px;
                border: 1px solid #aaa;
                border-radius: 4px;
                background: #f0f0f0;
            }
            QToolButton:hover {
                background: #ddd;
            }
            QToolButton:checked {
                background: #4a90d9;
                color: white;
                border: 1px solid #2a70b9;
            }
        """

    def get_active_tool(self):
        return self.canvas_controller.active_tool

    def _on_text_requested(self, x, y, layer, doc_controller):
        from views.text_dialog import TextDialog

        dialog = TextDialog(
            color=self.text_tool.color,
            font_path=self.text_tool.font_path,
            font_size=self.text_tool.font_size,
        )

        if not dialog.exec_():
            return

        self.text_tool.place_text(
            x, y,
            dialog.get_text(),
            dialog.get_color(),
            dialog.get_font_path(),
            dialog.get_font_size(),
            layer,
            doc_controller,
        )
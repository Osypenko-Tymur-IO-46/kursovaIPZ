from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSlider, QSpinBox, QPushButton, QComboBox, QCheckBox, QColorDialog, QStackedWidget, QSizePolicy
from PyQt5.QtCore import Qt

from tools.brush_tool import BrushTool
from tools.eraser_tool import EraserTool
from tools.fill_tool import FillTool
from tools.shape_tool import ShapeTool
from tools.text_tool import TextTool
from tools.move_tool import MoveTool
from tools.resize_tool import ResizeTool
from tools.rotate_tool import RotateTool


class PropertiesPanel(QWidget):

    def __init__(self, toolbar, parent=None):
        super().__init__(parent)
        self.toolbar = toolbar
        self.setFixedWidth(200)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("<b>Tool Options</b>"))

        self._stack = QStackedWidget()
        self._stack.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        layout.addWidget(self._stack)
        layout.addStretch()

        self._pages = {
            "brush":  self._build_brush_page(),
            "eraser": self._build_eraser_page(),
            "fill":   self._build_fill_page(),
            "shape":  self._build_shape_page(),
            "text":   self._build_empty_page("No options"),
            "move":   self._build_empty_page("No options"),
            "resize": self._build_empty_page("Drag up/down to resize"),
            "rotate": self._build_empty_page("Drag left/right to rotate"),
        }

        for page in self._pages.values():
            self._stack.addWidget(page)

        self._show_page("brush")

    def _build_empty_page(self, message):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.addWidget(QLabel(message))
        return w

    def _build_brush_page(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(4)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("Color:"))
        self._brush_color_btn = QPushButton()
        self._brush_color_btn.setFixedHeight(24)
        self._brush_color_btn.clicked.connect(self._pick_brush_color)
        layout.addWidget(self._brush_color_btn)

        layout.addWidget(QLabel("Size:"))
        self._brush_size = QSpinBox()
        self._brush_size.setRange(1, 200)
        self._brush_size.setValue(10)
        self._brush_size.valueChanged.connect(
            lambda v: setattr(self.toolbar.brush_tool, "size", v)
        )
        layout.addWidget(self._brush_size)

        self._update_color_btn(self._brush_color_btn, self.toolbar.brush_tool.color)
        return w

    def _pick_brush_color(self):
        color = self._open_color_dialog(self.toolbar.brush_tool.color)
        if color:
            self.toolbar.brush_tool.color = color
            self._update_color_btn(self._brush_color_btn, color)


    def _build_eraser_page(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(4)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("Size:"))
        self._eraser_size = QSpinBox()
        self._eraser_size.setRange(1, 200)
        self._eraser_size.setValue(20)
        self._eraser_size.valueChanged.connect(
            lambda v: setattr(self.toolbar.eraser_tool, "size", v)
        )
        layout.addWidget(self._eraser_size)
        return w


    def _build_fill_page(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(4)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("Color:"))
        self._fill_color_btn = QPushButton()
        self._fill_color_btn.setFixedHeight(24)
        self._fill_color_btn.clicked.connect(self._pick_fill_color)
        layout.addWidget(self._fill_color_btn)

        layout.addWidget(QLabel("Tolerance:"))
        self._fill_tolerance = QSpinBox()
        self._fill_tolerance.setRange(0, 255)
        self._fill_tolerance.setValue(32)
        self._fill_tolerance.valueChanged.connect(
            lambda v: setattr(self.toolbar.fill_tool, "tolerance", v)
        )
        layout.addWidget(self._fill_tolerance)

        self._update_color_btn(self._fill_color_btn, self.toolbar.fill_tool.color)
        return w

    def _pick_fill_color(self):
        color = self._open_color_dialog(self.toolbar.fill_tool.color)
        if color:
            self.toolbar.fill_tool.color = color
            self._update_color_btn(self._fill_color_btn, color)


    def _build_shape_page(self):
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setSpacing(4)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("Shape:"))
        self._shape_combo = QComboBox()
        self._shape_combo.addItems(["Rectangle", "Ellipse", "Line", "Triangle"])
        self._shape_combo.currentTextChanged.connect(self._on_shape_changed)
        layout.addWidget(self._shape_combo)

        self._shape_filled = QCheckBox("Filled")
        self._shape_filled.stateChanged.connect(
            lambda s: setattr(self.toolbar.shape_tool, "filled", s == Qt.Checked)
        )
        layout.addWidget(self._shape_filled)

        self._shape_fill_row = QWidget()
        fill_row_layout = QHBoxLayout(self._shape_fill_row)
        fill_row_layout.setContentsMargins(0, 0, 0, 0)
        fill_row_layout.addWidget(QLabel("Fill:"))
        self._shape_fill_btn = QPushButton()
        self._shape_fill_btn.setFixedHeight(24)
        self._shape_fill_btn.clicked.connect(self._pick_shape_fill)
        fill_row_layout.addWidget(self._shape_fill_btn)
        layout.addWidget(self._shape_fill_row)

        stroke_row = QHBoxLayout()
        stroke_row.addWidget(QLabel("Stroke:"))
        self._shape_stroke_btn = QPushButton()
        self._shape_stroke_btn.setFixedHeight(24)
        self._shape_stroke_btn.clicked.connect(self._pick_shape_stroke)
        stroke_row.addWidget(self._shape_stroke_btn)
        layout.addLayout(stroke_row)

        layout.addWidget(QLabel("Stroke width:"))
        self._shape_stroke_width = QSpinBox()
        self._shape_stroke_width.setRange(0, 50)
        self._shape_stroke_width.setValue(2)
        self._shape_stroke_width.valueChanged.connect(
            lambda v: setattr(self.toolbar.shape_tool, "stroke_width", v)
        )
        layout.addWidget(self._shape_stroke_width)

        self._update_color_btn(self._shape_stroke_btn, self.toolbar.shape_tool.stroke_color)
        self._update_color_btn(self._shape_fill_btn, (200, 200, 200, 255))
        return w

    def _on_shape_changed(self, text):
        self.toolbar.shape_tool.shape = text.lower()

    def _pick_shape_fill(self):
        current = self.toolbar.shape_tool.fill_color or (200, 200, 200, 255)
        color = self._open_color_dialog(current)
        if color:
            self.toolbar.shape_tool.fill_color = color
            self._update_color_btn(self._shape_fill_btn, color)

    def _pick_shape_stroke(self):
        color = self._open_color_dialog(self.toolbar.shape_tool.stroke_color)
        if color:
            self.toolbar.shape_tool.stroke_color = color
            self._update_color_btn(self._shape_stroke_btn, color)

    def _show_page(self, key):
        page = self._pages.get(key)
        if page:
            self._stack.setCurrentWidget(page)

    def on_tool_changed(self, tool):
        if isinstance(tool, BrushTool):
            self._show_page("brush")
        elif isinstance(tool, EraserTool):
            self._show_page("eraser")
        elif isinstance(tool, FillTool):
            self._show_page("fill")
        elif isinstance(tool, ShapeTool):
            self._show_page("shape")
        elif isinstance(tool, TextTool):
            self._show_page("text")
        elif isinstance(tool, MoveTool):
            self._show_page("move")
        elif isinstance(tool, ResizeTool):
            self._show_page("resize")
        elif isinstance(tool, RotateTool):
            self._show_page("rotate")

    def _open_color_dialog(self, current_color):
        r, g, b, a = current_color
        initial = __import__('PyQt5.QtGui', fromlist=['QColor']).QColor(r, g, b, a)
        color = QColorDialog.getColor(initial, self, options=QColorDialog.ShowAlphaChannel)
        if color.isValid():
            return (color.red(), color.green(), color.blue(), color.alpha())
        return None

    def _update_color_btn(self, btn, color):
        r, g, b, a = color
        btn.setStyleSheet(
            f"background-color: rgba({r},{g},{b},{a}); border: 1px solid #aaa;"
        )
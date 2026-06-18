from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QSpinBox, QPushButton, QComboBox, QColorDialog, QDialogButtonBox
from PyQt5.QtGui import QColor

from utils.font_utils import get_fonts


class TextDialog(QDialog):

    def __init__(self, color=(0, 0, 0, 255), font_path=None, font_size=24, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Place Text")
        self.setMinimumWidth(360)

        self._color     = color
        self._font_size = font_size
        self._fonts     = get_fonts()  

        self._build_ui()

        if font_path:
            for name, path in self._fonts.items():
                if path == font_path:
                    self._font_combo.setCurrentText(name)
                    break


    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        layout.addWidget(QLabel("Text:"))
        self._text_input = QLineEdit()
        self._text_input.setPlaceholderText("Enter text...")
        layout.addWidget(self._text_input)

        font_row = QHBoxLayout()
        font_row.addWidget(QLabel("Font:"))
        self._font_combo = QComboBox()
        if self._fonts:
            self._font_combo.addItems(self._fonts.keys())
        else:
            self._font_combo.addItem("Default (no fonts found)")
            self._font_combo.setEnabled(False)
        font_row.addWidget(self._font_combo, 1)
        layout.addLayout(font_row)

        size_row = QHBoxLayout()
        size_row.addWidget(QLabel("Size:"))
        self._size_spin = QSpinBox()
        self._size_spin.setRange(4, 512)
        self._size_spin.setValue(self._font_size)
        self._size_spin.setSuffix(" px")
        size_row.addWidget(self._size_spin)
        size_row.addStretch()
        layout.addLayout(size_row)

        color_row = QHBoxLayout()
        color_row.addWidget(QLabel("Color:"))
        self._color_preview = QPushButton()
        self._color_preview.setFixedSize(32, 24)
        self._color_preview.clicked.connect(self._pick_color)
        self._update_color_preview()
        color_row.addWidget(self._color_preview)
        color_row.addStretch()
        layout.addLayout(color_row)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _pick_color(self):
        r, g, b, a = self._color
        initial = QColor(r, g, b, a)
        color = QColorDialog.getColor(initial, self, options=QColorDialog.ShowAlphaChannel)
        if color.isValid():
            self._color = (color.red(), color.green(), color.blue(), color.alpha())
            self._update_color_preview()

    def _update_color_preview(self):
        r, g, b, a = self._color
        self._color_preview.setStyleSheet(
            f"background-color: rgba({r},{g},{b},{a}); border: 1px solid #aaa;"
        )


    def get_text(self):
        return self._text_input.text()

    def get_color(self):
        return self._color

    def get_font_size(self):
        return self._size_spin.value()

    def get_font_path(self):
        name = self._font_combo.currentText()
        return self._fonts.get(name)
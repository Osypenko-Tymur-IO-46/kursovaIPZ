from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QPixmap, QImage
 
from utils.qt_utils import pil_to_qimage
 
 
class CanvasWidget(QWidget):
 
    ZOOM_MIN = 0.1
    ZOOM_MAX = 32.0
    ZOOM_STEP = 1.15 
 
    def __init__(self, doc_controller, canvas_controller, parent=None):
        super().__init__(parent)
        self.doc_controller = doc_controller
        self.canvas_controller = canvas_controller
 
        self.zoom = 1.0
        self.offset = [0.0, 0.0]
 
        self._pan_active = False
        self._pan_last = None 
 
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.StrongFocus)
 
        self.doc_controller.register_on_change(self.update)
 
 
    def screen_to_doc(self, screen_x, screen_y):
        doc_x = (screen_x - self.offset[0]) / self.zoom
        doc_y = (screen_y - self.offset[1]) / self.zoom
        return int(doc_x), int(doc_y)
 
    def doc_to_screen(self, doc_x, doc_y):
        screen_x = doc_x * self.zoom + self.offset[0]
        screen_y = doc_y * self.zoom + self.offset[1]
        return screen_x, screen_y
 
 
    def paintEvent(self, event):
        if self.doc_controller.document is None:
            return
 
        painter = QPainter(self)
 
        self._draw_checkerboard(painter)
 
        flat = self.doc_controller.document.flatten()
        qimage = pil_to_qimage(flat)
        pixmap = QPixmap.fromImage(qimage)
 
        scaled_w = int(self.doc_controller.document.width * self.zoom)
        scaled_h = int(self.doc_controller.document.height * self.zoom)
        scaled = pixmap.scaled(scaled_w, scaled_h, Qt.KeepAspectRatio, Qt.FastTransformation)
 
        painter.drawPixmap(int(self.offset[0]), int(self.offset[1]), scaled)
        painter.end()
 
    def _draw_checkerboard(self, painter):
        doc = self.doc_controller.document
        if doc is None:
            return
 
        from PyQt5.QtGui import QColor, QBrush
        from PyQt5.QtCore import QRect
 
        tile = 16 
        color_a = QColor(204, 204, 204)
        color_b = QColor(255, 255, 255)
 
        scaled_w = int(doc.width * self.zoom)
        scaled_h = int(doc.height * self.zoom)
        ox = int(self.offset[0])
        oy = int(self.offset[1])
 
        cols = (scaled_w // tile) + 1
        rows = (scaled_h // tile) + 1
 
        painter.setClipRect(ox, oy, scaled_w, scaled_h)
        for row in range(rows):
            for col in range(cols):
                color = color_a if (row + col) % 2 == 0 else color_b
                painter.fillRect(
                    QRect(ox + col * tile, oy + row * tile, tile, tile),
                    color
                )
        painter.setClipping(False)
 
    def mousePressEvent(self, event):
        if event.button() == Qt.MiddleButton:
            self._pan_active = True
            self._pan_last = (event.x(), event.y())
            self.setCursor(Qt.ClosedHandCursor)
            return
 
        x, y = self.screen_to_doc(event.x(), event.y())
        self.canvas_controller.mouse_press(x, y, event.button())
 
    def mouseMoveEvent(self, event):
        if self._pan_active:
            dx = event.x() - self._pan_last[0]
            dy = event.y() - self._pan_last[1]
            self.offset[0] += dx
            self.offset[1] += dy
            self._pan_last = (event.x(), event.y())
            self.update()
            return
 
        x, y = self.screen_to_doc(event.x(), event.y())
        self.canvas_controller.mouse_move(x, y, event.buttons())
 
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MiddleButton:
            self._pan_active = False
            self.setCursor(Qt.ArrowCursor)
            return
 
        x, y = self.screen_to_doc(event.x(), event.y())
        self.canvas_controller.mouse_release(x, y, event.button())
 
 
    def wheelEvent(self, event):
        delta = event.angleDelta().y()
        if delta == 0:
            return
 
        old_zoom = self.zoom
        if delta > 0:
            new_zoom = min(self.zoom * self.ZOOM_STEP, self.ZOOM_MAX)
        else:
            new_zoom = max(self.zoom / self.ZOOM_STEP, self.ZOOM_MIN)
 
        center_x = self.width() / 2
        center_y = self.height() / 2
        self.offset[0] = center_x - (center_x - self.offset[0]) * (new_zoom / old_zoom)
        self.offset[1] = center_y - (center_y - self.offset[1]) * (new_zoom / old_zoom)
        self.zoom = new_zoom
        self.update()
 
 
    def center_document(self):
        if self.doc_controller.document is None:
            return
        doc = self.doc_controller.document
        self.offset[0] = (self.width() - doc.width * self.zoom) / 2
        self.offset[1] = (self.height() - doc.height * self.zoom) / 2
        self.update()

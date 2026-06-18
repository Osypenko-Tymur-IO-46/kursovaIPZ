from PyQt5.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QAction, QFileDialog, QMessageBox
from PyQt5.QtCore import Qt, QTimer
from controllers.document_controller import DocumentController
from controllers.layer_controller import LayerController
from controllers.canvas_controller import CanvasController
from views.canvas_widget import CanvasWidget
from views.toolbar import Toolbar
from views.properties_panel import PropertiesPanel
from views.layer_panel import LayerPanel


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Raster Editor")
        self.resize(1200, 800)

        self.doc_controller    = DocumentController()
        self.layer_controller  = LayerController(self.doc_controller)
        self.canvas_controller = CanvasController(self.doc_controller)

        self.toolbar           = Toolbar(self.canvas_controller, self.doc_controller)
        self.canvas_widget     = CanvasWidget(self.doc_controller, self.canvas_controller)
        self.properties_panel  = PropertiesPanel(self.toolbar)
        self.layer_panel       = LayerPanel(self.doc_controller, self.layer_controller)

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas_widget)
        layout.addWidget(self.properties_panel)
        layout.addWidget(self.layer_panel)
        self.setCentralWidget(central)

        original_set_tool = self.canvas_controller.set_tool
        def set_tool_and_notify(tool):
            original_set_tool(tool)
            self.properties_panel.on_tool_changed(tool)
        self.canvas_controller.set_tool = set_tool_and_notify

        self._build_menu()

        self.doc_controller.new_document(800, 600)
        QTimer.singleShot(0, self.canvas_widget.center_document)

        self.doc_controller.register_on_change(self._update_title)


    def _build_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("File")

        act_new = QAction("New", self)
        act_new.setShortcut("Ctrl+N")
        act_new.triggered.connect(self._on_new)
        file_menu.addAction(act_new)

        act_open = QAction("Open", self)
        act_open.setShortcut("Ctrl+O")
        act_open.triggered.connect(self._on_open)
        file_menu.addAction(act_open)

        file_menu.addSeparator()

        act_save = QAction("Save", self)
        act_save.setShortcut("Ctrl+S")
        act_save.triggered.connect(self._on_save)
        file_menu.addAction(act_save)

        act_save_as = QAction("Save As", self)
        act_save_as.setShortcut("Ctrl+Shift+S")
        act_save_as.triggered.connect(self._on_save_as)
        file_menu.addAction(act_save_as)

        act_export = QAction("Export", self)
        act_export.setShortcut("Ctrl+E")
        act_export.triggered.connect(self._on_export)
        file_menu.addAction(act_export)

        edit_menu = menubar.addMenu("Edit")

        act_undo = QAction("Undo", self)
        act_undo.setShortcut("Ctrl+Z")
        act_undo.triggered.connect(self.doc_controller.undo)
        edit_menu.addAction(act_undo)

        act_redo = QAction("Redo", self)
        act_redo.setShortcut("Ctrl+Y")
        act_redo.triggered.connect(self.doc_controller.redo)
        edit_menu.addAction(act_redo)


    def _on_new(self):
        if self._confirm_discard():
            self.doc_controller.new_document(800, 600)
            self.canvas_widget.center_document()

    def _on_open(self):
        if not self._confirm_discard():
            return
        path, _ = QFileDialog.getOpenFileName(
            self, "Open", "", "Images (*.png *.jpg *.bmp *.tiff)"
        )
        if path:
            self.doc_controller.open_document(path)
            self.canvas_widget.center_document()

    def _on_save(self):
        if self.doc_controller.document.file_path is None:
            self._on_save_as()
        else:
            self.doc_controller.save()

    def _on_save_as(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Save As", "", "PNG (*.png);;BMP (*.bmp);;TIFF (*.tiff)"
        )
        if path:
            self.doc_controller.save_as(path)

    def _on_export(self):
        path, _ = QFileDialog.getSaveFileName(
            self, "Export", "", "PNG (*.png);;JPEG (*.jpg);;BMP (*.bmp)"
        )
        if path:
            self.doc_controller.export(path)


    def _confirm_discard(self):
        doc = self.doc_controller.document
        if doc is None or not doc.modified:
            return True
        reply = QMessageBox.question(
            self,
            "Unsaved changes",
            f"{doc.get_display_name()} has unsaved changes. Discard them?",
            QMessageBox.Discard | QMessageBox.Cancel
        )
        return reply == QMessageBox.Discard

    def _update_title(self):
        doc = self.doc_controller.document
        if doc is None:
            self.setWindowTitle("Raster Editor")
        else:
            self.setWindowTitle(f"Raster Editor — {doc.get_display_name()}")

    # ------------------------------------------------------------------
    # Close event
    # ------------------------------------------------------------------

    def closeEvent(self, event):
        if self._confirm_discard():
            event.accept()
        else:
            event.ignore()
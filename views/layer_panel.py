from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QListWidget, QListWidgetItem, QSlider, QPushButton, QAbstractItemView
from PyQt5.QtCore import Qt
 
 
class LayerPanel(QWidget):
 
    def __init__(self, doc_controller, layer_controller, parent=None):
        super().__init__(parent)
        self.doc_controller   = doc_controller
        self.layer_controller = layer_controller
 
        self.setFixedWidth(180)
 
        self._refreshing = False
 
        self._build_ui()
        doc_controller.register_on_change(self.refresh)
 
 
    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)
        layout.setAlignment(Qt.AlignTop)
 
        layout.addWidget(QLabel("<b>Layers</b>"))
 

        self._list = QListWidget()
        self._list.setSelectionMode(QAbstractItemView.SingleSelection)
        self._list.setDragDropMode(QAbstractItemView.NoDragDrop)

        self._list.setEditTriggers(QAbstractItemView.DoubleClicked)
        self._list.currentRowChanged.connect(self._on_row_changed)
        self._list.itemChanged.connect(self._on_item_changed)
        layout.addWidget(self._list)
 

        layout.addWidget(QLabel("Opacity:"))
        self._opacity_slider = QSlider(Qt.Horizontal)
        self._opacity_slider.setRange(0, 100)
        self._opacity_slider.setValue(100)
        self._opacity_slider.valueChanged.connect(self._on_opacity_changed)
        layout.addWidget(self._opacity_slider)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(4)
 
        self._btn_add    = QPushButton("+")
        self._btn_delete = QPushButton("−")
        self._btn_up     = QPushButton("↑")
        self._btn_down   = QPushButton("↓")
 
        for btn in (self._btn_add, self._btn_delete, self._btn_up, self._btn_down):
            btn.setFixedHeight(26)
            btn_layout.addWidget(btn)
 
        self._btn_add.setToolTip("Add layer")
        self._btn_delete.setToolTip("Delete layer")
        self._btn_up.setToolTip("Move layer up")
        self._btn_down.setToolTip("Move layer down")
 
        self._btn_add.clicked.connect(self._on_add)
        self._btn_delete.clicked.connect(self._on_delete)
        self._btn_up.clicked.connect(self._on_move_up)
        self._btn_down.clicked.connect(self._on_move_down)
 
        layout.addLayout(btn_layout)
 
 
    def refresh(self):
        doc = self.doc_controller.document
        if doc is None:
            self._list.clear()
            return
 
        self._refreshing = True
        self._list.clear()
 
        stack  = doc.layer_stack
        layers = stack._layers 
 
        for layer in reversed(layers):
            item = QListWidgetItem(layer.name)
            item.setFlags(
                Qt.ItemIsEnabled |
                Qt.ItemIsSelectable |
                Qt.ItemIsUserCheckable |
                Qt.ItemIsEditable
            )
            item.setCheckState(Qt.Checked if layer.visible else Qt.Unchecked)
            item.setData(Qt.UserRole, layer.id)
            self._list.addItem(item)
 
        active = stack.active_layer
        if active is not None:
            active_display_row = self._display_row_for_id(active.id)
            if active_display_row is not None:
                self._list.setCurrentRow(active_display_row)
                self._opacity_slider.setValue(int(active.opacity * 100))
 
        self._refreshing = False
 
 
    def _display_row_for_id(self, layer_id):
        for i in range(self._list.count()):
            if self._list.item(i).data(Qt.UserRole) == layer_id:
                return i
        return None
 
    def _stack_index_for_display_row(self, display_row):
        doc = self.doc_controller.document
        if doc is None:
            return None
        n = len(doc.layer_stack._layers)
        return n - 1 - display_row
 
 
    def _on_row_changed(self, display_row):
        if self._refreshing or display_row < 0:
            return
        stack_index = self._stack_index_for_display_row(display_row)
        if stack_index is None:
            return
        self.layer_controller.set_active_layer(stack_index)
 
        layer = self.doc_controller.document.layer_stack._layers[stack_index]
        self._refreshing = True
        self._opacity_slider.setValue(int(layer.opacity * 100))
        self._refreshing = False
 
    def _on_item_changed(self, item):
        if self._refreshing:
            return

        doc = self.doc_controller.document
        if doc is None:
            return

        layer_id  = item.data(Qt.UserRole)
        visible   = item.checkState() == Qt.Checked
        new_name  = item.text().strip()

        layer = doc.layer_stack.get_by_id(layer_id)
        if layer is None:
            return

        if layer.visible != visible:
            stack_index = doc.layer_stack.index_of(layer_id)
            self.layer_controller.set_active_layer(stack_index)
            self.layer_controller.set_visible(visible)

        if new_name and new_name != layer.name:
            stack_index = doc.layer_stack.index_of(layer_id)
            self.layer_controller.set_active_layer(stack_index)
            self.layer_controller.rename_layer(new_name)
 
    def _on_opacity_changed(self, value):
        if self._refreshing:
            return
        self.layer_controller.set_opacity(value / 100.0)
 
 
    def _on_add(self):
        doc = self.doc_controller.document
        if doc is None:
            return
        n = len(doc.layer_stack._layers)
        self.layer_controller.add_layer(name=f"Layer {n + 1}")
 
    def _on_delete(self):
        self.layer_controller.delete_layer()
 
    def _on_move_up(self):
        self.layer_controller.move_layer_up()
 
    def _on_move_down(self):
        self.layer_controller.move_layer_down()

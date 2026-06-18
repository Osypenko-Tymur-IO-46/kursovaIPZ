from models.Layer import Layer
from commands.layer_command import LayerCommand
from commands.layer_reorder_command import LayerReorderCommand
 
 
class LayerController:
 
    def __init__(self, doc_controller):
        self.doc_controller = doc_controller
 
 
    def _stack(self):
        return self.doc_controller.document.layer_stack
 
    def add_layer(self, name="New Layer"):
        doc = self.doc_controller.document
        layer = Layer(doc.width, doc.height, name=name)
        index = len(self._stack()._layers)
        command = LayerCommand(self._stack(), layer, index, action="add")
        self.doc_controller.push_command(command)
 
    def delete_layer(self):
        stack = self._stack()
        layer = stack.active_layer
        if layer is None:
            return
        
        if len(stack._layers) == 1:
            return
        index = stack.index_of(layer.id)
        command = LayerCommand(stack, layer, index, action="delete")
        self.doc_controller.push_command(command)
 
    def duplicate_layer(self):
        stack = self._stack()
        layer = stack.active_layer
        if layer is None:
            return
        doc = self.doc_controller.document
        new_layer = Layer(doc.width, doc.height, name=layer.name + " copy")
        new_layer.image = layer.snapshot()
        new_layer.position = layer.position
        new_layer.visible = layer.visible
        new_layer.opacity = layer.opacity
        index = stack.index_of(layer.id) + 1
        command = LayerCommand(stack, new_layer, index, action="add")
        self.doc_controller.push_command(command)
 
 
    def move_layer_up(self):
        stack = self._stack()
        layer = stack.active_layer
        if layer is None:
            return
        old_index = stack.index_of(layer.id)
        new_index = old_index + 1
        if new_index >= len(stack._layers):
            return
        command = LayerReorderCommand(stack, layer.id, old_index, new_index)
        self.doc_controller.push_command(command)
 
    def move_layer_down(self):
        stack = self._stack()
        layer = stack.active_layer
        if layer is None:
            return
        old_index = stack.index_of(layer.id)
        new_index = old_index - 1
        if new_index < 0:
            return
        command = LayerReorderCommand(stack, layer.id, old_index, new_index)
        self.doc_controller.push_command(command)
 
 
    def set_active_layer(self, index):
        self._stack().set_active(index)
        self.doc_controller.notify_change()
 
 
    def rename_layer(self, name):
        layer = self._stack().active_layer
        if layer is None:
            return
        layer.name = name
        self.doc_controller.notify_change()
 
    def set_opacity(self, opacity):
        layer = self._stack().active_layer
        if layer is None:
            return
        layer.opacity = opacity
        self.doc_controller.document.mark_modified()
        self.doc_controller.notify_change()
 
    def set_visible(self, visible):
        layer = self._stack().active_layer
        if layer is None:
            return
        layer.visible = visible
        self.doc_controller.document.mark_modified()
        self.doc_controller.notify_change()
 
    def toggle_visible(self):
        layer = self._stack().active_layer
        if layer is None:
            return
        layer.visible = not layer.visible
        self.doc_controller.document.mark_modified()
        self.doc_controller.notify_change()
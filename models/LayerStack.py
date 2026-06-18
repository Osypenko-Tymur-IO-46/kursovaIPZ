from PIL import Image
from models.Layer import Layer
 
 
class LayerStack:
 
    def __init__(self, canvas_width, canvas_height):
        self.canvas_width = canvas_width
        self.canvas_height = canvas_height
        self._layers = []
        self._active_index = None
 
    @property
    def active_layer(self):
        if self._active_index is None:
            return None
        return self._layers[self._active_index]
 
    def set_active(self, index):
        if not (0 <= index < len(self._layers)):
            raise IndexError(f"No layer at index {index}.")
        self._active_index = index


 
    def __len__(self):
        return len(self._layers)
 
    def __getitem__(self, index):
        return self._layers[index]
 
    def get_by_id(self, layer_id):
        for layer in self._layers:
            if layer.id == layer_id:
                return layer
        return None
 
    def index_of(self, layer_id):
        for i, layer in enumerate(self._layers):
            if layer.id == layer_id:
                return i
        return None
 
    

 
    def add_layer(self, layer, index=None):
        if index is None:
            self._layers.append(layer)
            self._active_index = len(self._layers) - 1
        else:
            self._layers.insert(index, layer)
            self._active_index = index
 
    def remove_layer(self, layer_id):
        index = self.index_of(layer_id)
        if index is None:
            raise ValueError(f"No layer with id {layer_id}.")
        self._layers.pop(index)
 
        if len(self._layers) == 0:
            self._active_index = None
        elif self._active_index >= len(self._layers):
            self._active_index = len(self._layers) - 1
 
    

 
    def move_layer(self, layer_id, new_index):
        old_index = self.index_of(layer_id)
        if old_index is None:
            raise ValueError(f"No layer with id {layer_id}.")
        new_index = max(0, min(new_index, len(self._layers) - 1))
 
        layer = self._layers.pop(old_index)
        self._layers.insert(new_index, layer)
 
        if self._active_index == old_index:
            self._active_index = new_index
        elif old_index < self._active_index <= new_index:
            self._active_index -= 1
        elif new_index <= self._active_index < old_index:
            self._active_index += 1
 
 
    def flatten(self):
        result = Image.new("RGBA", (self.canvas_width, self.canvas_height), (0, 0, 0, 0))
        for layer in self._layers:
            layer.composite_onto(result)
        return result


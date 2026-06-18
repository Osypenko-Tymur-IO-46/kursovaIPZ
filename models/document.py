from models.Layer import Layer
from models.LayerStack import LayerStack
 
 
class Document:
 
    def __init__(self, width, height, name="Untitled"):
        self.width = width
        self.height = height
        self.name = name
        self.file_path = None       
        self.modified = False       
 
        self.layer_stack = LayerStack(width, height)
 
        background = Layer(width, height, name="Background", color=(255, 255, 255, 255))
        self.layer_stack.add_layer(background)
 
    
 
    def get_active_layer(self):
        return self.layer_stack.active_layer
 
    def flatten(self):
        return self.layer_stack.flatten()
 
    
 
    def get_display_name(self):
        base = self.file_path if self.file_path else self.name
        return f"{base} *" if self.modified else base
 
    def mark_modified(self):
        self.modified = True
 
    def mark_saved(self, file_path):
        self.file_path = file_path
        self.modified = False

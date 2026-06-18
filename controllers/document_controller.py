from models.document import Document
from models.history import HistoryStack
from utils.file_io import load_document, save_document, export_image
 
 
class DocumentController:
 
    def __init__(self):
        self.document = None
        self.history = HistoryStack()
        self._on_change_callbacks = []  
 
 
    def register_on_change(self, callback):
        self._on_change_callbacks.append(callback)
 
    def notify_change(self):
        for callback in self._on_change_callbacks:
            callback()
 
    
 
    def new_document(self, width, height, name="Untitled"):
        self.document = Document(width, height, name)
        self.history.clear()
        self.notify_change()
 
    def open_document(self, file_path):
        self.document = load_document(file_path)
        self.history.clear()
        self.notify_change()
 
    
 
    def save(self):
        if self.document is None:
            return
        if self.document.file_path is None:
            # no path yet — caller should trigger save_as instead
            return
        save_document(self.document, self.document.file_path)
        self.document.mark_saved(self.document.file_path)
        self.notify_change()
 
    def save_as(self, file_path):
        if self.document is None:
            return
        save_document(self.document, file_path)
        self.document.mark_saved(file_path)
        self.notify_change()
 
    def export(self, file_path):
        if self.document is None:
            return
        flat = self.document.flatten()
        export_image(flat, file_path)
 
    
 
    def push_command(self, command):
        if self.document is None:
            return
        self.history.push(command)
        self.document.mark_modified()
        self.notify_change()
 
    def undo(self):
        if not self.history.can_undo():
            return
        self.history.undo()
        self.document.mark_modified()
        self.notify_change()
 
    def redo(self):
        if not self.history.can_redo():
            return
        self.history.redo()
        self.document.mark_modified()
        self.notify_change()
 
    def can_undo(self):
        return self.history.can_undo()
 
    def can_redo(self):
        return self.history.can_redo()
 
    
 
    def resize_canvas(self, new_width, new_height):
        if self.document is None:
            return
        self.document.width = new_width
        self.document.height = new_height
        self.document.layer_stack.canvas_width = new_width
        self.document.layer_stack.canvas_height = new_height
        self.document.mark_modified()
        self.notify_change()
 
    
 
    def get_active_layer(self):
        if self.document is None:
            return None
        return self.document.get_active_layer()

class CanvasController:
 
    def __init__(self, doc_controller):
        self.doc_controller = doc_controller
        self.active_tool = None
 
    
 
    def set_tool(self, tool):
        if self.active_tool is not None:
            self.active_tool.on_deactivate()
        self.active_tool = tool
        self.active_tool.on_activate()
 
    
    def mouse_press(self, x, y, button):
        if self.active_tool is None:
            return
        layer = self.doc_controller.get_active_layer()
        if layer is None:
            return
        self.active_tool.on_mouse_press(x, y, button, layer, self.doc_controller)
 
    def mouse_move(self, x, y, button):
        if self.active_tool is None:
            return
        layer = self.doc_controller.get_active_layer()
        if layer is None:
            return
        self.active_tool.on_mouse_move(x, y, button, layer, self.doc_controller)
 
    def mouse_release(self, x, y, button):
        if self.active_tool is None:
            return
        layer = self.doc_controller.get_active_layer()
        if layer is None:
            return
        self.active_tool.on_mouse_release(x, y, button, layer, self.doc_controller)
 
    
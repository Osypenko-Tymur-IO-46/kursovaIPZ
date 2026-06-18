class LayerReorderCommand:
 
    def __init__(self, layer_stack, layer_id, old_index, new_index):
        self.layer_stack = layer_stack
        self.layer_id = layer_id
        self.old_index = old_index
        self.new_index = new_index
 
    def execute(self):
        self.layer_stack.move_layer(self.layer_id, self.new_index)
 
    def undo(self):
        self.layer_stack.move_layer(self.layer_id, self.old_index)
 
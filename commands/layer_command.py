class LayerCommand:
 
    def __init__(self, layer_stack, layer, index, action):
        self.layer_stack = layer_stack
        self.layer = layer
        self.index = index
        self.action = action
 
    def execute(self):
        if self.action == "add":
            self.layer_stack.add_layer(self.layer, self.index)
        else:
            self.layer_stack.remove_layer(self.layer.id)
 
    def undo(self):
        if self.action == "add":
            self.layer_stack.remove_layer(self.layer.id)
        else:
            self.layer_stack.add_layer(self.layer, self.index)
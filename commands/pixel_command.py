class PixelCommand:
 
    def __init__(self, layer, before, after, name="Paint"):
        self.layer = layer
        self.before = before
        self.after = after
        self.name = name
 
    def execute(self):
        self.layer.image = self.after.copy()
 
    def undo(self):
        self.layer.image = self.before.copy()
 

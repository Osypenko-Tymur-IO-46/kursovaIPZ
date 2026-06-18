class TransformCommand:
 
    def __init__(self, layer, before_image, before_position, after_image, after_position, name="Transform"):
        self.layer = layer
        self.before_image = before_image
        self.before_position = before_position
        self.after_image = after_image
        self.after_position = after_position
        self.name = name
 
    def execute(self):
        self.layer.image = self.after_image.copy()
        self.layer.position = self.after_position
 
    def undo(self):
        self.layer.image = self.before_image.copy()
        self.layer.position = self.before_position
 

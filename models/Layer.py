import uuid
from PIL import Image
 
 
class Layer:

    def __init__(self, width, height, name="Layer", color=(0, 0, 0, 0), position=(0, 0)):
        if width <= 0 or height <= 0:
            raise ValueError(f"Layer dimensions must be positive, got {width}×{height}.")
 
        self.id = str(uuid.uuid4())
        self.name = name
        self.image = Image.new("RGBA", (width, height), color)
        self.position = position
        self.visible = True
        self.opacity = 1.0
 
    def snapshot(self):
        return self.image.copy()
 
    def restore(self, saved):
        if saved.size != self.image.size:
            raise ValueError(
                f"Snapshot size {saved.size} does not match "
                f"current layer size {self.image.size}."
            )
        self.image = saved.copy()
 
 
    def resize(self, width, height, resample=Image.LANCZOS):
        if width <= 0 or height <= 0:
            raise ValueError(f"Resize dimensions must be positive, got {width}×{height}.")
        self.image = self.image.resize((width, height), resample=resample)
 
 
    def composite_onto(self, target, canvas_offset=(0, 0)):
        if not self.visible:
            return
 
        lx, ly = self.position
        ox, oy = canvas_offset
        paste_x = lx + ox
        paste_y = ly + oy
 
        t_w, t_h = target.size
        src_x1 = max(0, -paste_x)
        src_y1 = max(0, -paste_y)
        src_x2 = min(self.image.width, t_w - paste_x)
        src_y2 = min(self.image.height, t_h - paste_y)
 
        if src_x2 <= src_x1 or src_y2 <= src_y1:
            return
 
        dst_x = paste_x + src_x1
        dst_y = paste_y + src_y1
 
        src_crop = self.image.crop((src_x1, src_y1, src_x2, src_y2))
 
        if self.opacity < 1.0:
            src_crop = apply_opacity(src_crop, self.opacity)
 
        dst_crop = target.crop(
            (dst_x, dst_y, dst_x + src_crop.width, dst_y + src_crop.height)
        )
        composited = Image.alpha_composite(dst_crop, src_crop)
        target.paste(composited, (dst_x, dst_y))
 
 
def apply_opacity(image, opacity):
    r, g, b, a = image.split()
    a = a.point(lambda v: int(v * opacity))
    return Image.merge("RGBA", (r, g, b, a))

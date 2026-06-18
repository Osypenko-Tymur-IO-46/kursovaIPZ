from PIL import Image
from models.document import Document
from models.Layer import Layer
 
 
def load_document(file_path):
    image = Image.open(file_path).convert("RGBA")
    width, height = image.size
 
    doc = Document(width, height, name=_filename(file_path))
    doc.file_path = file_path
 
    layer = doc.layer_stack._layers[0]
    layer.name = "Background"
    layer.image = image
 
    return doc
 
 
def save_document(document, file_path):
    flat = document.flatten()
    flat.save(file_path, format=_format_from_path(file_path))
 
 
def export_image(flat_image, file_path):
    fmt = _format_from_path(file_path)
    if fmt == "JPEG":
        flat_image = flat_image.convert("RGB")
    flat_image.save(file_path, format=fmt)
 
 
 
def _filename(file_path):
    import os
    return os.path.splitext(os.path.basename(file_path))[0]
 
 
def _format_from_path(file_path):
    import os
    ext = os.path.splitext(file_path)[1].lower()
    formats = {
        ".png":  "PNG",
        ".jpg":  "JPEG",
        ".jpeg": "JPEG",
        ".bmp":  "BMP",
        ".tiff": "TIFF",
        ".tif":  "TIFF",
    }
    return formats.get(ext, "PNG")

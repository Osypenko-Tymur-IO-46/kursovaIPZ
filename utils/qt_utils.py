from PyQt5.QtGui import QImage
from PIL import Image
 
 
def pil_to_qimage(pil_image):
    if pil_image.mode != "RGBA":
        pil_image = pil_image.convert("RGBA")
    data = pil_image.tobytes("raw", "RGBA")
    return QImage(data, pil_image.width, pil_image.height, QImage.Format_RGBA8888)
 
 
def qimage_to_pil(qimage):
    qimage = qimage.convertToFormat(QImage.Format_RGBA8888)
    width = qimage.width()
    height = qimage.height()
    ptr = qimage.bits()
    ptr.setsize(width * height * 4)
    return Image.frombytes("RGBA", (width, height), bytes(ptr))
 

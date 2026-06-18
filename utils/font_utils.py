import os
 
FONTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "fonts")
 
 
def get_fonts():
    if not os.path.isdir(FONTS_DIR):
        return {}
 
    fonts = {}
    for filename in sorted(os.listdir(FONTS_DIR)):
        if filename.lower().endswith((".ttf", ".otf")):
            path = os.path.join(FONTS_DIR, filename)
            name = _display_name(filename)
            fonts[name] = path
    return fonts
 
 
def _display_name(filename):
    name = os.path.splitext(filename)[0]
    name = name.replace("-", " ").replace("_", " ")
 
    result = []
    for char in name:
        if char.isupper() and result and result[-1] != " ":
            result.append(" ")
        result.append(char)
    name = "".join(result)
 
    return " ".join(name.split()).title()

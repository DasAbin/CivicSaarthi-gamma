import easyocr
import numpy as np
from PIL import Image
import io

# English + Hindi support
# Initialize reader once (lazy loading on first use)
_reader = None

def get_reader():
    global _reader
    if _reader is None:
        _reader = easyocr.Reader(["en", "hi"], gpu=False)
    return _reader

def extract_text_from_image(image_bytes: bytes):
    reader = get_reader()
    img = Image.open(io.BytesIO(image_bytes))
    img_np = np.array(img)

    results = reader.readtext(img_np, detail=0)
    text = "\n".join(results)

    return text

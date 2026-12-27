"""Image helpers for the haircut preview."""
import io

from PIL import Image, ImageOps

MAX_SIDE = 1536


def to_png_buffer(image_bytes: bytes) -> io.BytesIO:
    """Return an upright, size-capped PNG the image edit API accepts."""
    img = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    buf.name = "photo.png"  # the OpenAI client reads the file type from the name
    return buf

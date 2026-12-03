"""Prétraitement léger pour l’inférence TensorFlow."""

from PIL import Image, ImageOps
import numpy as np


def preprocess_image(image, target_size=(224, 224)):
    """Convertit une image en tableau RGB normalisé en [0, 1]."""
    if hasattr(image, "seek"):
        image.seek(0)
    pil_image = Image.open(image) if not isinstance(image, Image.Image) else image
    pil_image = ImageOps.exif_transpose(pil_image).convert("RGB")
    pil_image = pil_image.resize(target_size, Image.Resampling.LANCZOS)
    array = np.asarray(pil_image, dtype=np.float32)
    return np.expand_dims(array, axis=0)

"""
Error Level Analysis (ELA) module for detecting image tampering.
"""

import os
import tempfile
from PIL import Image, ImageChops


def perform_ela(image_path: str, quality: int = 90) -> dict:
    """
    Perform Error Level Analysis on an image to detect tampering.

    Args:
        image_path: Path to the image file.
        quality: JPEG recompression quality (default 90).

    Returns:
        dict with ela_score (max pixel diff) and ela_image path.
    """
    image = Image.open(image_path).convert("RGB")

    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        temp_path = tmp.name

    try:
        image.save(temp_path, "JPEG", quality=quality)
        compressed = Image.open(temp_path)
        ela_image = ImageChops.difference(image, compressed)

        extrema = ela_image.getextrema()
        max_diff = max(ex[1] for ex in extrema)
        
        ela_output_path = image_path.replace("uploads/", "uploads/ela_")
        ela_image.save(ela_output_path)

    finally:
        os.unlink(temp_path)

    return {
        "ela_score": max_diff,
        "ela_image_path": ela_output_path,
    }
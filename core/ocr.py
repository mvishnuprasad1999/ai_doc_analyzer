"""
OCR module for extracting text from document images.
"""

import pytesseract
from PIL import Image


def extract_text(image_path: str) -> dict:
    """
    Extract text from an image using Tesseract OCR.

    Args:
        image_path: Path to the image file.

    Returns:
        dict with extracted text and character count.
    """
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image).strip()

    return {
        "ocr_text": text,
        "text_length": len(text),
    }
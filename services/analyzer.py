"""
Document analysis orchestrator — combines ELA, OCR, and AI reasoning.
"""

from core.ela import perform_ela
from core.ocr import extract_text
from core.ai_reasoner import ai_fraud_reasoning


def analyze_document(image_path: str) -> dict:
    """
    Run full fraud analysis pipeline on a document image.

    Args:
        image_path: Path to the uploaded image.

    Returns:
        Report dict with ela_score, ocr data, and AI analysis.
    """
    ela_result = perform_ela(image_path)
    ocr_result = extract_text(image_path)
    ai_analysis = ai_fraud_reasoning(ela_result["ela_score"], ocr_result["ocr_text"])

    return {
        "ela_score": ela_result["ela_score"],
        "ela_image_path": ela_result.get("ela_image_path"),
        "ocr_text": ocr_result["ocr_text"],
        "text_length": ocr_result["text_length"],
        "ai_analysis": ai_analysis,
    }
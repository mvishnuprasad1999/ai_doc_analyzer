"""
AI reasoning module for fraud detection using LLM.
"""

from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

_llm = None  


def _get_llm() -> Ollama:
    """Return cached LLM instance (lazy init)."""
    global _llm
    if _llm is None:
        _llm = Ollama(model="llama3")
    return _llm


FRAUD_PROMPT = PromptTemplate(
    input_variables=["ela", "text"],
    template="""
You are an AI assistant that helps detect possible fraud in ID documents.

Explain the analysis in **simple language that a normal person can understand**.
Avoid technical terms like algorithms, OCR engines, or compression analysis.

Document Signals:
- Image Tampering Score (ELA): {ela}
- Extracted Text From Document:
{text}

Tasks:
1. Determine fraud risk level: LOW, MEDIUM, or HIGH
2. Explain the reason in simple everyday language.
3. Give practical verification steps someone can take.

Return ONLY in this exact format:

Risk Level: <LOW | MEDIUM | HIGH>

What We Found:
<Explain clearly in simple language what was checked>

What This Means:
<Explain whether the document looks normal or suspicious>

Recommended Next Steps:
<Simple actions someone can take to verify the document>
""",
)


def ai_fraud_reasoning(ela_score: int, text: str) -> str:
    """
    Use LLM to reason about document fraud signals.

    Args:
        ela_score: ELA tampering score (0–255).
        text: OCR-extracted text from document.

    Returns:
        Formatted fraud analysis string.
    """
    llm = _get_llm()
    formatted_prompt = FRAUD_PROMPT.format(ela=ela_score, text=text or "No text extracted.")
    response = llm.invoke(formatted_prompt)
    return response
# 🪪 AI ID Fraud Detection System

> A prototype that analyzes uploaded ID document images and produces a structured forgery risk report using Error Level Analysis (ELA), OCR, and LLM reasoning.

---

## 🧠 How It Works

| Step | Tool | Purpose |
|------|------|---------|
| 1 | **FastAPI** | Accepts and validates the uploaded image |
| 2 | **PIL (ELA)** | Detects pixel-level tampering via Error Level Analysis |
| 3 | **Tesseract OCR** | Extracts text content from the document |
| 4 | **Ollama / LLaMA 3** | Reasons about fraud signals in plain language |
| 5 | **Streamlit** | Displays the structured fraud detection report |

### What is ELA?
Error Level Analysis re-compresses the image at a known quality and compares pixel differences. Tampered regions compress differently than untouched areas — showing up as brighter zones. A **high ELA score** indicates possible editing.

---

## 📁 Project Structure

```
ai_doc_analyzer/
│
├── core/                        # Pure analysis modules
│   ├── __init__.py
│   ├── ela.py                   # Error Level Analysis (tampering detection)
│   ├── ocr.py                   # OCR text extraction via Tesseract
│   └── ai_reasoner.py           # LLM fraud reasoning via Ollama
│
├── services/                    # Orchestration layer
│   ├── __init__.py
│   └── analyzer.py              # Combines ELA + OCR + AI into one report
│
├── uploads/                     # Temporary uploaded files (auto-cleaned)
│   └── .gitkeep
│
├── app.py                       # Streamlit frontend (UI)
├── main.py                      # FastAPI backend (API)
├── config.py                    # Centralized settings
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) (system binary)
- [Ollama](https://ollama.com) with LLaMA 3 model

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-doc-analyzer.git
cd ai-doc-analyzer
```

### 2. Create virtual environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR binary

**Windows:** Download from https://github.com/UB-Mannheim/tesseract/wiki

Then add to `core/ocr.py` if needed:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

**Linux:**
```bash
sudo apt install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

### 5. Install Ollama and pull LLaMA 3
```bash
# Install from https://ollama.com
ollama pull llama3
ollama serve
```

---

## 🚀 Running the App

Open **two terminals** inside the project folder:

**Terminal 1 — Backend (FastAPI):**
```bash
uvicorn main:app --reload
```
API runs at: `http://127.0.0.1:8000`

**Terminal 2 — Frontend (Streamlit):**
```bash
streamlit run app.py
```
UI opens at: `http://localhost:8501`

---

## 📊 Sample Report Output

```
Risk Level: MEDIUM

What We Found:
The image shows some signs of editing in the corner regions.
The document text appears readable but some fields look inconsistent.

What This Means:
The document may have been digitally altered. The ID photo area
shows higher compression differences than expected for an authentic scan.

Recommended Next Steps:
- Request the original physical document
- Cross-check the ID number with the issuing authority
- Verify the photo matches official records
```

---

## 🔌 API Reference

### `POST /analyze`
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -F "file=@sample_id.jpg"
```

**Response:**
```json
{
  "ela_score": 42,
  "text_length": 318,
  "ocr_text": "JOHN DOE\nDOB: 01/01/1990\n...",
  "ai_analysis": "Risk Level: LOW\n\nWhat We Found:\n..."
}
```

### `GET /health`
```json
{ "status": "ok" }
```

---

## 🛡️ ELA Score Guide

| Score | Risk Level | Meaning |
|-------|-----------|---------|
| 0 – 29 | 🟢 LOW | Image appears unmodified |
| 30 – 79 | 🟡 MEDIUM | Some signs of possible editing |
| 80+ | 🔴 HIGH | Image likely tampered with |

---

## 🧰 Tech Stack

- **FastAPI** — REST API backend
- **Streamlit** — Interactive web frontend
- **Pillow** — Image processing & ELA
- **Pytesseract** — OCR text extraction
- **LangChain + Ollama** — Local LLM reasoning (LLaMA 3)
- **Uvicorn** — ASGI server

---

## 📌 Limitations

- ELA works best on JPEG images; PNG results may vary
- OCR accuracy depends on image quality and resolution
- LLM reasoning is non-deterministic — results may vary per run
- This is a **prototype**, not a production fraud detection system

---

## 📄 License

MIT License
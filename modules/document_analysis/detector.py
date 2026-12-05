from datetime import datetime, timezone
from pathlib import Path
from pypdf import PdfReader
from docx import Document
import re


def extract_text(file_path):

    path = Path(file_path)

    extension = path.suffix.lower()

    if extension == ".txt":

        return path.read_text(
            encoding="utf-8",
            errors="replace"
        )

    elif extension == ".pdf":

        reader = PdfReader(str(path))

        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif extension == ".docx":

        document = Document(str(path))

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    else:

        raise ValueError("Unsupported document format")


def analyze_document(file_path):

    text = extract_text(file_path)

    content = text.lower()

    indicators = []

    suspicious_phrases = [
        "share your otp",
        "verify your bank account",
        "send your password",
        "claim your prize",
        "transfer money immediately",
        "account will be blocked"
    ]

    for phrase in suspicious_phrases:

        if phrase in content:

            indicators.append(
                "Potentially suspicious phrase detected: " + phrase
            )

    urls = re.findall(
        r"https?://[^\s<>\"']+",
        text
    )

    if urls:

        indicators.append(
            f"Document contains {len(urls)} URL(s) requiring inspection."
        )

    risk_score = min(len(indicators) * 25, 100)

    if risk_score >= 60:

        risk_level = "High"
        prediction = "Document contains multiple warning indicators"

    elif risk_score >= 25:

        risk_level = "Medium"
        prediction = "Document requires further review"

    else:

        risk_level = "Low"
        prediction = "No configured warning phrases detected"

    if not indicators:

        indicators.append(
            "No configured warning phrases detected."
        )

    return {
        "module": "document_analysis",
        "prediction": prediction,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "indicators": indicators,
        "extracted_text": text[:2000],
        "explanation": "Assessment based on: " + ", ".join(indicators),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
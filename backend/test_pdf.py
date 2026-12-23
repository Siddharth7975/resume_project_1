
from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf


pdf_path = Path("sid_latest_Resume.pdf")

try:
    pdf_bytes = pdf_path.read_bytes()

    extracted_text = extract_text_from_pdf(pdf_bytes)

    print("\nPDF extraction successful!")
    print("Extracted characters:", len(extracted_text))

    print("\nExtracted Resume Content:")
    print("-" * 50)
    print(extracted_text)

except Exception as error:
    print("PDF extraction failed!")
    print(type(error).__name__, error)


import fitz


class PDFExtractionError(Exception):
    """Raised when PDF text extraction fails."""


class EmptyPDFError(PDFExtractionError):
    """Raised when the PDF contains no extractable text."""


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """
    Extract text from an uploaded PDF using PyMuPDF.

    Args:
        pdf_bytes: Raw bytes of the uploaded PDF.

    Returns:
        Extracted and cleaned text.
    """

    if not pdf_bytes:
        raise PDFExtractionError("Uploaded PDF is empty.")

    try:
        with fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        ) as document:

            if document.needs_pass:
                raise PDFExtractionError(
                    "Password-protected PDFs are not supported."
                )

            extracted_pages = []

            for page_number, page in enumerate(document, start=1):

                page_text = page.get_text("text")

                if page_text.strip():
                    extracted_pages.append(
                        f"\n--- Page {page_number} ---\n{page_text}"
                    )

            extracted_text = "\n".join(extracted_pages).strip()

            if not extracted_text:
                raise EmptyPDFError(
                    "No extractable text found. "
                    "The PDF may be scanned or image-based."
                )

            return extracted_text

    except PDFExtractionError:
        raise

    except Exception as error:
        raise PDFExtractionError(
            "Unable to process the uploaded PDF."
        ) from error

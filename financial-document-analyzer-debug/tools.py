## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

def read_financial_document(path: str = "data/sample.pdf") -> str:
    """Read text from a PDF file on disk.

    Args:
        path: Path of the PDF file.

    Returns:
        The extracted text from the PDF.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"PDF not found: {path}")

    if PdfReader is None:
        raise RuntimeError("PDF parsing dependency missing. Install 'pypdf'.")

    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        content = page.extract_text() or ""
        while "\n\n" in content:
            content = content.replace("\n\n", "\n")
        pages.append(content.strip())

    return "\n".join([p for p in pages if p])

def analyze_investment_tool(financial_document_data: str) -> str:
    # TODO: Implement investment analysis logic here
    if not financial_document_data.strip():
        return "No financial data found in the document."
    return "Investment analysis functionality to be implemented"

def create_risk_assessment_tool(financial_document_data: str) -> str:
    # TODO: Implement risk assessment logic here
    if not financial_document_data.strip():
        return "No financial data found in the document."
    return "Risk assessment functionality to be implemented"

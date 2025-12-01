import re
from docx import Document
import PyPDF2

def extract_urls_from_text(text):
    pattern = r'https?://[^\s)]+'
    return re.findall(pattern, text)

def extract_from_docx(path):
    doc = Document(path)
    full_text = "\n".join([p.text for p in doc.paragraphs])
    return extract_urls_from_text(full_text)

def extract_from_pdf(path):
    urls = []
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text = page.extract_text() or ""
            urls.extend(extract_urls_from_text(text))
    return urls

def extract_from_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return extract_urls_from_text(text)

def extract_links(file_path):
    if file_path.endswith(".docx"):
        return extract_from_docx(file_path)
    elif file_path.endswith(".pdf"):
        return extract_from_pdf(file_path)
    elif file_path.endswith(".txt"):
        return extract_from_txt(file_path)
    else:
        raise ValueError("Unsupported file type")

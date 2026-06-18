
from io import BytesIO
import re
import pdfplumber
from docx import Document

def extract_text(file):
    name=file.filename.lower()
    data=file.file.read()
    if name.endswith(".pdf"):
        txt=""
        with pdfplumber.open(BytesIO(data)) as pdf:
            for p in pdf.pages:
                txt += p.extract_text() or ""
        return txt
    if name.endswith(".docx"):
        doc=Document(BytesIO(data))
        return "\n".join(x.text for x in doc.paragraphs)
    if name.endswith(".txt"):
        return data.decode("utf-8","ignore")
    return ""

def extract_year(text):
    m=re.search(r"(20\d{2})",text)
    return int(m.group(1)) if m else None

def extract_standard(text):
    pats=[
        r"Standard\s*Number[:\s]*([A-Za-z0-9-]+)",
        r"رقم\s*المعيار[:\s]*([A-Za-z0-9-]+)"
    ]
    for p in pats:
        m=re.search(p,text,re.IGNORECASE)
        if m:
            return m.group(1)
    return None

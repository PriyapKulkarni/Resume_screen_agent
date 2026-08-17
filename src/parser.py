import re
from pathlib import Path
import fitz
from docx import Document

def clean_text(text):
    text=text.replace("\x00"," ")
    text=re.sub(r"[ \t]+"," ",text)
    text=re.sub(r"\n\s*\n+","\n\n",text)
    return text.strip()

def extract_text(path):
    ext=Path(path).suffix.lower()
    if ext==".pdf":
        with fitz.open(path) as doc:
            return clean_text("\n".join(p.get_text() for p in doc))
    if ext==".docx":
        doc=Document(path)
        parts=[p.text for p in doc.paragraphs if p.text.strip()]
        for table in doc.tables:
            for row in table.rows:
                cells=[c.text.strip() for c in row.cells if c.text.strip()]
                if cells: parts.append(" | ".join(cells))
        return clean_text("\n".join(parts))
    if ext==".txt":
        return clean_text(Path(path).read_text(encoding="utf-8",errors="ignore"))
    raise ValueError(f"Unsupported file type: {ext}")

def get_candidate_name(text,file_name):
    m=re.search(r"(?im)^\s*name\s*[:\-]\s*(.+?)\s*$",text)
    if m: return m.group(1).strip()
    for line in text.splitlines():
        line=line.strip()
        if line and line.lower() not in {"resume","cv","curriculum vitae"} and len(line)<=80:
            return line
    return Path(file_name).stem.replace("_"," ").replace("-"," ").title()

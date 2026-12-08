from pathlib import Path
from io import BytesIO
from docx import Document
from pypdf import PdfReader
from .cleaner import normalize_pages
from ..exceptions import DocumentParseError
from ..schemas import ParsedDocument,PageText
class DocumentProcessor:
    def __init__(self,max_file_mb=15,max_pages=80):
        self.max_bytes=max_file_mb*1024*1024
        self.max_pages=max_pages
    def parse(self,filename:str,content:bytes)->ParsedDocument:
        if len(content)>self.max_bytes: raise DocumentParseError("This file is larger than the 15 MB limit.")
        suffix=Path(filename or "pasted.txt").suffix.lower()
        try:
            if suffix==".pdf":
                reader=PdfReader(BytesIO(content))
                if reader.is_encrypted: raise DocumentParseError("This PDF is password-protected.")
                if len(reader.pages)>self.max_pages: raise DocumentParseError("This PDF exceeds the page limit.")
                pages=normalize_pages([(p.extract_text() or "") for p in reader.pages])
            elif suffix==".docx":
                doc=Document(BytesIO(content))
                parts=[p.text for p in doc.paragraphs if p.text.strip()]
                for table in doc.tables:
                    parts.extend(" | ".join(cell.text.strip() for cell in row.cells) for row in table.rows)
                joined="\n".join(parts)
                pages=[joined[i:i+2200] for i in range(0,len(joined),2200)] or [""]
            elif suffix in (".txt",".md",""):
                pages=[content.decode("utf-8-sig")]
            elif suffix==".doc":
                raise DocumentParseError("Old .doc files are not supported. Save as .docx or PDF.")
            else: raise DocumentParseError("Supported formats are PDF, DOCX, TXT, and Markdown.")
            joined="\n\n".join(pages).strip()
            if not joined: raise DocumentParseError("No readable text was found. Scanned PDFs may need OCR first.")
            return ParsedDocument(filename=filename,text=joined,pages=[PageText(page=i+1,text=p) for i,p in enumerate(pages)])
        except DocumentParseError: raise
        except Exception as exc: raise DocumentParseError(f"Could not read this document: {exc}") from exc
    def parse_text(self,text:str,filename="Pasted text"):
        if not (text or "").strip(): raise DocumentParseError("Paste some assignment text first.")
        return ParsedDocument(filename=filename,text=text.strip(),pages=[PageText(page=1,text=text.strip())])

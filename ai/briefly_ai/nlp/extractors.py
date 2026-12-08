import json,re
from pathlib import Path
from dateparser.search import search_dates
LEXICON=json.loads((Path(__file__).with_name("instruction_words.json")).read_text(encoding="utf-8"))
def extract_instruction_words(text):
    low=(text or "").lower()
    return sorted({term for term in LEXICON if re.search(r"(?<!\w)"+re.escape(term)+r"(?!\w)",low)})
def extract_due_date(text):
    results=search_dates(text or "",settings={"PREFER_DATES_FROM":"future","RETURN_AS_TIMEZONE_AWARE":False})
    if results: return results[0][1].date().isoformat()
    match=re.search(r"\b(week\s+\d+|in\s+\d+\s+weeks?)\b",text or "",re.I)
    return match.group(0) if match else None
def extract_word_count(text):
    m=re.search(r"\b(\d[\d,]*)\s*(?:-|to|–)\s*(\d[\d,]*)\s*words?\b",text or "",re.I)
    if m: return f"{m.group(1)}–{m.group(2)} words"
    m=re.search(r"\b(\d[\d,]*)\s*words?\b",text or "",re.I)
    return f"{m.group(1)} words" if m else None
def extract_submission_format(text):
    terms=["PDF","DOCX","PowerPoint","presentation","report","essay","poster","video"]
    found=[x for x in terms if re.search(r"\b"+re.escape(x)+r"\b",text or "",re.I)]
    return ", ".join(found) if found else None
def extract_referencing_style(text):
    return next((s for s in ["Harvard","APA","IEEE","Vancouver","MLA","Chicago"] if re.search(s,text or "",re.I)),None)
def extract_headings(text):
    return [line.strip("# ").strip() for line in (text or "").splitlines() if re.match(r"^\s*(?:#{1,6}\s+|\d+(?:\.\d+)*[.)]?\s+)[A-Z]",line)]
def count_words(text): return len(re.findall(r"\b[\w'-]+\b",text or ""))
def count_citations(text):
    author=len(re.findall(r"\([A-Z][A-Za-z-]+(?: et al\.)?,?\s*(?:19|20)\d{2}[a-z]?\)",text or ""))
    numeric=len(re.findall(r"\[(?:\d+(?:\s*[,–-]\s*\d+)*)\]",text or ""))
    return {"author-year":author,"numeric":numeric,"mixed":int(bool(author and numeric)),"none":int(not author and not numeric)}
def has_reference_list(text): return bool(re.search(r"(?im)^\s*(references|bibliography|reference list)\s*$",text or ""))

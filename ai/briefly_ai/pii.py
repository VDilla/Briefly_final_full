import re
EMAIL=re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
PHONE=re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?)\d{3,4}[\s-]?\d{3,4}(?!\w)")
STUDENT_ID=re.compile(r"(?i)\b(?:student\s*id|registration\s*(?:no|number)|index\s*no)\s*[:#-]?\s*[A-Z0-9/-]{5,}\b")
def redact_pii(text:str)->str:
    value=EMAIL.sub("[REDACTED_EMAIL]",text or "")
    value=STUDENT_ID.sub("[REDACTED_ID]",value)
    return PHONE.sub("[REDACTED_PHONE]",value)

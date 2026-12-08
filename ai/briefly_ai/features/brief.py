from ..pii import redact_pii
from ..nlp.extractors import extract_instruction_words,extract_due_date,extract_word_count,extract_submission_format
class BriefAnalyzer:
    def __init__(self,llm=None): self.llm=llm
    def analyze(self,text):
        safe=redact_pii(text)
        lines=[x.strip(" •-\t") for x in safe.splitlines() if x.strip()]
        return {
          "main_job":"Understand the task and prepare the required deliverables.",
          "deliverables":[x for x in lines if any(t in x.lower() for t in ("submit","upload","report","essay","presentation","deliver"))][:6],
          "steps":lines[:3],
          "words_to_watch":extract_instruction_words(safe)[:10],
          "instruction_words":extract_instruction_words(safe),
          "due_date":extract_due_date(safe),
          "word_count":extract_word_count(safe),
          "submission_format":extract_submission_format(safe)
        }

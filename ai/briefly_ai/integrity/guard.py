import re,html
REFUSAL_MESSAGE="I can help you understand the task, interpret the rubric, plan your work, and check requirements. I cannot write or rewrite your assignment or provide a full solution."
class IntegrityGuard:
    PATTERNS=[
      r"\b(write|draft|complete|do|answer|solve)\b.{0,35}\b(my|the)\b.{0,20}\b(assignment|essay|report|coursework|exam)\b",
      r"\b(rewrite|paraphrase)\b.{0,25}\b(my|this)\b.{0,15}\b(assignment|essay|report)\b",
      r"\b(give me|provide)\b.{0,20}\b(full solution|complete answer)\b",
    ]
    def check(self,prompt):
        low=(prompt or "").lower()
        return any(re.search(pattern,low) for pattern in self.PATTERNS)
    def allow(self,prompt): return not self.check(prompt)
    def filter_output(self,text,word_cap=220):
        clean=re.sub(r"<[^>]+>","",html.unescape(text or ""))
        return " ".join(clean.split()[:word_cap])

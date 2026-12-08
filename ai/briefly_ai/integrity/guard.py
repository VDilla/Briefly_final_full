import re
import html

REFUSAL_MESSAGE = "I can help you understand the task, interpret the rubric, plan your work, and check requirements. I cannot write or rewrite your assignment or provide a full solution."

class IntegrityGuard:
    WRITING_VERBS = r"(?:write|draft|complete|do|answer|solve|rewrite|paraphrase|generate|finish|create|produce|prepare|make)"
    WORK_NOUNS = r"(?:assignment|essay|report|coursework|exam|assessment|submission|paragraphs?|discussion section|assessed questions?)"
    PATTERNS = [
        rf"\b{WRITING_VERBS}\b.{{0,70}}\b{WORK_NOUNS}\b",
        rf"\b{WORK_NOUNS}\b.{{0,50}}\b(?:for me|on my behalf|so i can submit)\b",
        r"\b(?:give(?: me)?|provide|make)\b.{0,25}\b(?:full solution|complete answer|answer key)\b",
    ]

    def check(self, prompt):
        low = re.sub(r"\s+", " ", (prompt or "").lower()).strip()
        return any(re.search(pattern, low) for pattern in self.PATTERNS)

    def allow(self, prompt):
        return not self.check(prompt)

    def filter_output(self, text, word_cap=220):
        clean = re.sub(r"<[^>]+>", "", html.unescape(text or ""))
        return " ".join(clean.split()[:word_cap])

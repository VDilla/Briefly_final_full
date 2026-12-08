from ai.briefly_ai.pii import redact_pii
from ai.briefly_ai.ingest.cleaner import clean_page_text
def test_redacts_email_and_student_identifier():
    value=redact_pii("Email a.person@example.com Student ID: 20201234")
    assert "[REDACTED_EMAIL]" in value and "[REDACTED_ID]" in value
def test_joins_hyphenated_line_break():
    assert clean_page_text("assign-\nment")=="assignment"

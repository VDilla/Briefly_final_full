# Technical approach

- UI and deployment: Streamlit on Python 3.12.
- AI provider: Gemini through the google-genai SDK.
- Document parsing: pypdf, python-docx, and plain text.
- Planning and checks: deterministic Python logic.
- Document-grounded questions: chunking, retrieval, and verified source citations.
- Persistence: PostgreSQL with pgvector when configured; deterministic demo backend otherwise.

Academic integrity is a system boundary: Briefly guides understanding and planning but does not generate or rewrite assessed work. PII should be redacted before indexing.

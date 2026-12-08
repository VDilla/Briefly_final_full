# Briefly — AI Assignment Companion

Briefly helps students understand assignment briefs, interpret rubrics, make realistic plans, ask questions grounded in their own documents, and review a draft against requirements.

**GUIDE, NOT GENERATE.** Briefly does not write or rewrite assignments, produce full solutions, or grade work.

## Current implementation status

The repository contains the initial Streamlit application and the AI/backend foundations. The Read, Marking, Plan, Ask, and Review screens are available. Demo data is currently session-local in Streamlit. PostgreSQL migrations and service modules are foundations only; the application facade does not yet connect the UI to Neon persistence, account management, or production retention services.

The Review screen provides basic deterministic checks and is not a grade. The Ask screen retrieves from currently loaded text chunks and displays chunk identifiers; it is not yet the full production hybrid vector/FTS RAG architecture described in the project specification.

## Run locally

1. Use Python 3.12.
2. Install dependencies with pip install -r requirements.txt.
3. Run streamlit run app.py.
4. Set GEMINI_API_KEY in Streamlit secrets or environment for Gemini responses. Without a key, deterministic demo responses are available.

## Streamlit Community Cloud

- Repository: https://github.com/VDilla/Briefly_final_full
- Branch: main
- Main file path: app.py
- Secrets example: .streamlit/secrets.toml.example

Never commit real API keys or database connection strings.

## Core workflow

1. Read — brief breakdown.
2. Marking — rubric guidance and checklist.
3. Plan — study schedule and PDF export.
4. Ask — questions grounded in loaded brief/notes with source chunk IDs.
5. Review — basic word-count, citation-marker, and reference-list checks.

## Project tracking

Issues #1–#24 have been created in the requested order and remain open. The issue bodies record the intended milestone and intended owner.

The four GitHub milestones and the private Projects board/workflows have not been created: the available GitHub connector actions do not provide milestone creation or GitHub Projects mutations. The repository is currently public, not private. Change visibility in GitHub Settings if a private repository is required.

## Project layout

See the README files in frontend/, backend/, ai/, data/, docs/, and tests/.

## Privacy and academic integrity

Use only documents you have permission to upload. PII redaction is applied before brief analysis and chunking. The demo backend is session-local; do not use it for confidential material. Production account isolation and persistent data controls must be implemented and security-reviewed before deployment with real student data.

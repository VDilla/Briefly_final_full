"""Manual live smoke test outline.

Requires a dedicated test Neon database and Gemini key. Never run against production student data.
Expected flow: create account, create assignment, upload brief, brief breakdown, rubric,
planner, cited ask, review, history, notifications, and account deletion.
"""
def test_live_smoke_is_opt_in():
    import os
    if os.getenv("RUN_LIVE_SMOKE") != "1":
        assert True
        return
    assert os.getenv("DATABASE_URL")
    assert os.getenv("GEMINI_API_KEY")

from ai.briefly_ai.features.ask import AskEngine,NO_ANSWER
from ai.briefly_ai.features.review import ReviewEngine,compute_review_score
from ai.briefly_ai.rag.chunker import chunk_document
def test_ask_returns_source_citation():
    chunks=chunk_document("The report deadline is 30 June.",source="brief")
    result=AskEngine().ask("What is the deadline?",chunks)
    assert result["grounded"] and result["citations"]
def test_unknown_question_is_not_guessed():
    assert AskEngine().ask("What is a lecturer's personal phone number?",[])["answer"]==NO_ANSWER
def test_review_counts_words():
    assert ReviewEngine().review("A small student draft.")["metrics"]["word_count"]==4
def test_review_score_weighted():
    assert compute_review_score([{"weight":100,"status":"met"}])==100

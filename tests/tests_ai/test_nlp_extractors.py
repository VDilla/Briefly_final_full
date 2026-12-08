from ai.briefly_ai.nlp.extractors import extract_instruction_words,extract_word_count,count_words
def test_instruction_words():
    assert "compare" in extract_instruction_words("Compare two options.")
def test_word_count_range():
    assert extract_word_count("Write 1,500–1,800 words")=="1,500–1,800 words"
def test_count_words():
    assert count_words("one two three")==3

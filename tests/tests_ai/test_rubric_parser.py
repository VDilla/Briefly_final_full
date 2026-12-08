from ai.briefly_ai.nlp.rubric_parser import parse_rubric_candidates,normalise_weights
def test_weights_sum_to_100():
    result=normalise_weights([{"criterion":"A","weight":20},{"criterion":"B","weight":30},{"criterion":"C","weight":50}])
    assert sum(x["weight"] for x in result)==100
def test_parses_percentage():
    assert parse_rubric_candidates("Research 20%")[0]["weight"]==20

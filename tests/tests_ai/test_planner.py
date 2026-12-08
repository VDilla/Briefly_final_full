from ai.briefly_ai.features.planner import Planner
def test_plan_has_five_stages():
    result=Planner().make_plan("Small",5)
    assert result["total_hours"]>0 and len(result["stages"])==5
def test_plan_shares_sum_to_one():
    result=Planner().make_plan()
    assert round(sum(x["share"] for x in result["stages"]),2)==1

from ..nlp.extractors import count_words,count_citations,has_reference_list,extract_headings
def compute_review_score(criteria):
    total=sum(int(x.get("weight",0)) for x in criteria)
    if not total: return 0
    earned=sum(int(x.get("weight",0))*(1 if x.get("status")=="met" else .5 if x.get("status")=="part" else 0) for x in criteria)
    return round(earned/total*100)
class ReviewEngine:
    def review(self,draft,brief="",rubric=""):
        metrics={"word_count":count_words(draft),"citation_count":sum(count_citations(draft).values()),"has_reference_list":has_reference_list(draft),"heading_count":len(extract_headings(draft))}
        requirements=[
          {"requirement":"Draft contains text","status":"met" if bool(draft.strip()) else "miss","evidence":"Checked automatically."},
          {"requirement":"Reference list is present","status":"met" if metrics["has_reference_list"] else "miss","evidence":"Checked automatically."}
        ]
        return {"criteria":[],"requirements":requirements,"score":0,"metrics":metrics}

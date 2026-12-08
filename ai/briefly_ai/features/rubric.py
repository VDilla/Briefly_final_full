from ..nlp.rubric_parser import parse_rubric_candidates,normalise_weights
class RubricAnalyzer:
    def analyze(self,text):
        criteria=normalise_weights(parse_rubric_candidates(text))
        if not criteria:
            criteria=[{"criterion":line.strip(" •-"),"weight":0} for line in text.splitlines() if len(line.strip())>12][:10]
        return [{"criterion":x["criterion"],"weight":x["weight"],
          "what_to_do":"Identify the evidence this criterion asks for in your own work.",
          "how_to_earn_marks":"Check your work against the exact wording and level descriptors."} for x in criteria]

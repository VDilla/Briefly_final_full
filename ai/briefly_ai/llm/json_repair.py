import json
def parse_and_repair(text:str):
    candidate=(text or "").strip()
    try:
        return json.loads(candidate)
    except json.JSONDecodeError:
        start,end=candidate.find("{"),candidate.rfind("}")
        if start>=0 and end>start:
            return json.loads(candidate[start:end+1])
        raise

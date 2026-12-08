import re
def parse_rubric_candidates(text):
    rows=[]
    for line in (text or "").splitlines():
        clean=line.strip(" •\t-")
        match=re.search(r"(.+?)\s+(\d{1,3})\s*%",clean)
        if match: rows.append({"criterion":match.group(1).strip(" :-"),"weight":int(match.group(2))})
    return rows
def normalise_weights(items):
    if not items: return []
    raw=[max(0,int(x.get("weight",0))) for x in items]
    total=sum(raw)
    if total<=0:
        base,rem=divmod(100,len(items))
        return [{**item,"weight":base+(1 if i<rem else 0)} for i,item in enumerate(items)]
    scaled=[x*100/total for x in raw]
    floors=[int(x) for x in scaled]
    for i in sorted(range(len(items)),key=lambda n:scaled[n]-floors[n],reverse=True)[:100-sum(floors)]: floors[i]+=1
    return [{**item,"weight":floors[i]} for i,item in enumerate(items)]

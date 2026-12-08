import re
from collections import defaultdict
def rrf_fuse(vector_results,lexical_results,k=60):
    scores=defaultdict(float); items={}
    for result_list in (vector_results,lexical_results):
        for rank,item in enumerate(result_list,1):
            key=item.get("id") if isinstance(item,dict) else item[0]
            items[key]=item; scores[key]+=1/(k+rank)
    return sorted([{"item":items[key],"score":score} for key,score in scores.items()],key=lambda x:x["score"],reverse=True)
def rewrite_query(question,history):
    if not history: return question
    return "Question: "+question+"\nRecent context: "+" ".join(str(x) for x in history[-4:])
class HybridRetriever:
    def retrieve(self,question,chunks,top_k=6):
        terms=set(re.findall(r"\w+",question.lower())); scored=[]
        for chunk in chunks:
            body=chunk.text if hasattr(chunk,"text") else chunk.get("text","")
            hit=len(terms & set(re.findall(r"\w+",body.lower())))
            if hit: scored.append((hit,chunk))
        return sorted(scored,key=lambda x:x[0],reverse=True)[:top_k]

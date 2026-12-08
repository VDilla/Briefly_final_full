from ..integrity.guard import IntegrityGuard,REFUSAL_MESSAGE
from ..rag.retriever import HybridRetriever
NO_ANSWER="I cannot find this in your documents. Your lecturer is the best person to ask."
class AskEngine:
    def __init__(self,llm=None): self.llm,self.guard,self.retriever=llm,IntegrityGuard(),HybridRetriever()
    def ask(self,question,chunks,history=None):
        if not self.guard.allow(question): return {"answer":REFUSAL_MESSAGE,"citations":[],"grounded":False}
        found=self.retriever.retrieve(question,chunks)
        if not found: return {"answer":NO_ANSWER,"citations":[],"grounded":False}
        citations=[getattr(chunk,"chunk_id",str(i)) for i,(_,chunk) in enumerate(found)]
        excerpts=" ".join(getattr(chunk,"text","") for _,chunk in found)
        answer=self.llm.generate_text("Answer only from these excerpts. Cite chunk IDs. Question: "+question+"\nExcerpts: "+excerpts) if self.llm else "The relevant part of your uploaded material says: "+excerpts[:650]
        return {"answer":self.guard.filter_output(answer),"citations":citations,"grounded":True}

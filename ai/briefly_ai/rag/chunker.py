import re
from ..schemas import DocumentChunk
def chunk_document(text,target_tokens=400,overlap_tokens=50,source="document"):
    words=re.findall(r"\S+",text or "")
    if not words: return []
    size=max(40,target_tokens); overlap=max(0,min(overlap_tokens,size//2))
    chunks=[]; start=0; index=0
    while start<len(words):
        end=min(len(words),start+size)
        chunks.append(DocumentChunk(chunk_id=f"{source}:{index+1}",text=" ".join(words[start:end])))
        if end==len(words): break
        start=max(start+1,end-overlap); index+=1
    return chunks

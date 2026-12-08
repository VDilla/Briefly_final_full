import re
def clean_page_text(text:str)->str:
    value=re.sub(r"-\s*\n\s*(?=\w)","",text or "")
    value=value.replace("\u2022","•").replace("\uf0b7","•")
    value=re.sub(r"[ \t]+"," ",value)
    value=re.sub(r"\n{3,}","\n\n",value)
    return value.strip()
def normalize_pages(pages):
    cleaned=[clean_page_text(p) for p in pages]
    if len(cleaned)<3: return cleaned
    lines=[set(x for x in p.splitlines() if x.strip()) for p in cleaned]
    threshold=max(1,int(len(cleaned)*.6))
    all_lines=set.union(*lines) if lines else set()
    repeated={line for line in all_lines if sum(line in page for page in lines)>=threshold}
    return ["\n".join(line for line in page.splitlines() if line not in repeated).strip() for page in cleaned]

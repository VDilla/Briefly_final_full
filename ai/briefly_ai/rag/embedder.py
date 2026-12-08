class Embedder:
    def __init__(self,client=None): self.client=client
    def documents(self,texts):
        return self.client.embed_texts(texts,task_type="RETRIEVAL_DOCUMENT") if self.client else []
    def query(self,text):
        return self.client.embed_texts([text],task_type="RETRIEVAL_QUERY")[0] if self.client else []

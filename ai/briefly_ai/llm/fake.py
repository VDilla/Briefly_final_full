class FakeLLM:
    """Deterministic offline mock for tests and demo mode."""
    def generate_text(self,prompt:str,**kwargs)->str:
        return "I can explain the requirements in your uploaded documents. I cannot write or rewrite your assignment."
    def generate_structured(self,prompt,schema=None,**kwargs): return {}
    def embed_texts(self,texts,**kwargs): return [[0.0]*768 for _ in texts]

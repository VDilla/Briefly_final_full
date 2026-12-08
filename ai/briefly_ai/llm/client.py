import os,time,random
from google import genai
from google.genai import types
from ..exceptions import LLMError,RateLimitError
from .json_repair import parse_and_repair
class GeminiClient:
    def __init__(self,api_key=None,model=None,usage_hook=None):
        key=api_key or os.getenv("GEMINI_API_KEY")
        if not key: raise LLMError("GEMINI_API_KEY is not configured.")
        self.client=genai.Client(api_key=key)
        self.model=model or os.getenv("GEMINI_MODEL","gemini-3.5-flash-lite")
        self.usage_hook=usage_hook
    def verify_text_model(self,model=None):
        mdl=model or self.model
        try:
            self.client.models.get(model=mdl)
            return True
        except Exception as exc:
            raise LLMError(f"Gemini model '{mdl}' could not be verified: {exc}") from exc
    def generate_text(self,prompt,model=None,**kwargs):
        for attempt in range(3):
            try:
                response=self.client.models.generate_content(model=model or self.model,contents=prompt)
                usage=getattr(response,"usage_metadata",None)
                if self.usage_hook and usage: self.usage_hook(usage)
                return response.text or ""
            except Exception as exc:
                message=str(exc).lower()
                if attempt<2 and any(x in message for x in ("429","503","timeout","temporarily")):
                    time.sleep((2**attempt)+random.random()); continue
                if "429" in message: raise RateLimitError("Gemini rate limit reached.") from exc
                raise LLMError(f"Gemini request failed: {exc}") from exc
    def generate_structured(self,prompt,schema=None,**kwargs):
        try: return parse_and_repair(self.generate_text(prompt))
        except Exception as exc: raise LLMError("Gemini response was not valid JSON.") from exc
    def embed_texts(self,texts,task_type="RETRIEVAL_DOCUMENT",**kwargs):
        vectors=[]
        for start in range(0,len(texts),32):
            response=self.client.models.embed_content(model="gemini-embedding-001",contents=texts[start:start+32],config=types.EmbedContentConfig(task_type=task_type,output_dimensionality=768))
            vectors.extend([item.values for item in response.embeddings])
        return vectors
    def transcribe_audio(self,audio_bytes,prompt,mime_type="audio/wav"):
        response=self.client.models.generate_content(model=self.model,contents=[types.Part.from_bytes(data=audio_bytes,mime_type=mime_type),prompt])
        return response.text or ""
    def extract_pdf_multimodal(self,pdf_bytes,prompt):
        response=self.client.models.generate_content(model=self.model,contents=[types.Part.from_bytes(data=pdf_bytes,mime_type="application/pdf"),prompt])
        return response.text or ""

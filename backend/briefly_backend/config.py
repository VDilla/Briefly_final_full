import os
def _secret(name,default=None):
    try:
        import streamlit as st
        value=st.secrets.get(name,default)
    except Exception: value=default
    return os.getenv(name,value)
def get_settings():
    return {"DATABASE_URL":_secret("DATABASE_URL"),"GEMINI_API_KEY":_secret("GEMINI_API_KEY"),"GEMINI_MODEL":_secret("GEMINI_MODEL","gemini-3.5-flash-lite"),"embedding_model":"gemini-embedding-001","speech_model":"gemini-3.5-flash-lite"}
def derive_direct_database_url(url):
    return url.replace("-pooler.",".",1) if url else url

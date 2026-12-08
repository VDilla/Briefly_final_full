from dataclasses import dataclass
@dataclass(frozen=True)
class AIConfig:
    main_model: str = "gemini-3.5-flash-lite"
    lite_model: str = "gemini-3.5-flash-lite"
    embedding_model: str = "gemini-embedding-001"
    speech_model: str = "gemini-3.5-flash-lite"
    embedding_dims: int = 768
    ask_mode: str = "rag"
    rag_top_k: int = 6
    rag_score_threshold: float = 0.012
    chunk_target_tokens: int = 400
    chunk_overlap_tokens: int = 50
    max_file_mb: int = 15
    max_pages: int = 80
    max_audio_bytes: int = 2 * 1024 * 1024
    max_audio_seconds: int = 60
    request_timeout_s: float = 45.0
    max_retries: int = 3

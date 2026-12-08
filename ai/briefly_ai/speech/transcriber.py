import io,wave
from ..exceptions import AudioError
class SpeechTranscriber:
    def __init__(self,client,max_bytes=2*1024*1024,max_seconds=60):
        self.client,self.max_bytes,self.max_seconds=client,max_bytes,max_seconds
    def transcribe(self,audio_bytes,prompt="Transcribe the student's question accurately."):
        if len(audio_bytes)>self.max_bytes: raise AudioError("Audio must be 2 MB or smaller.")
        try:
            with wave.open(io.BytesIO(audio_bytes),"rb") as wav:
                duration=wav.getnframes()/float(wav.getframerate())
                if duration>self.max_seconds: raise AudioError("Audio must be 60 seconds or shorter.")
        except AudioError: raise
        except Exception as exc: raise AudioError("Please provide a valid WAV recording.") from exc
        return self.client.transcribe_audio(audio_bytes,prompt)

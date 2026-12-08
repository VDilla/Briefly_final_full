class BrieflyAIError(Exception): pass
class DocumentParseError(BrieflyAIError): pass
class RateLimitError(BrieflyAIError): pass
class LLMError(BrieflyAIError): pass
class IntegrityViolationError(BrieflyAIError): pass
class AudioError(BrieflyAIError): pass

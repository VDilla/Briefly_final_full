class BackendError(Exception): pass
class SessionExpired(BackendError): pass
class PasswordRequired(BackendError): pass

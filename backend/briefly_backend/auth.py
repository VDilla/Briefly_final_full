import hashlib,secrets,time
from argon2 import PasswordHasher
from .errors import SessionExpired
_hasher=PasswordHasher()
def hash_password(password):
    if len(password)<8: raise ValueError("Use at least 8 characters.")
    return _hasher.hash(password)
def verify_password(password_hash,password):
    try: return _hasher.verify(password_hash,password)
    except Exception: return False
def new_session_token(): return secrets.token_urlsafe(32)
def hash_session_token(token): return hashlib.sha256(token.encode()).hexdigest()
def session_is_valid(created_at,last_seen_at,now=None):
    now=now or time.time()
    if now-last_seen_at>600 or now-created_at>7*86400: raise SessionExpired("Please sign in again.")
    return True

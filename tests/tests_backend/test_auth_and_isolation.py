import pytest
from backend.briefly_backend.auth import hash_password,verify_password,session_is_valid
from backend.briefly_backend.errors import SessionExpired
def test_password_hashing():
    hashed=hash_password("correct horse battery")
    assert verify_password(hashed,"correct horse battery")
    assert not verify_password(hashed,"wrong password")
def test_idle_session_expiry():
    with pytest.raises(SessionExpired): session_is_valid(0,0,now=601)

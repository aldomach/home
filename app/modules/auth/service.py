import hashlib
import hmac
import secrets
import time
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError, InvalidHashError
from sqlalchemy import delete, select, func, text
from app.database.models import User, LoginSession, LoginAttempt

COOKIE = "home_session"
LOGIN_CSRF = "home_login_csrf"
TTL = 8 * 3600
WINDOW = 300
LIMIT = 8
HASHER = PasswordHasher(time_cost=3, memory_cost=65536, parallelism=2)
DUMMY = HASHER.hash(secrets.token_urlsafe(32))

def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

def random_token():
    return secrets.token_urlsafe(32)

def valid_token(value):
    return isinstance(value, str) and 20 <= len(value) <= 128 and value.isascii()

def same(a, b):
    return valid_token(a) and valid_token(b) and hmac.compare_digest(a, b)

def current(db, raw):
    if not valid_token(raw):
        return None, None
    login = db.get(LoginSession, digest(raw))
    if login is None or login.expires_at <= int(time.time()):
        return None, None
    user = db.get(User, login.user_id)
    if user is None or not user.enabled:
        return None, None
    return user, login

def reserve_attempt(db, username, peer):
    # Serialize check + insertion before expensive Argon2 work. SQLite only.
    db.execute(text("BEGIN IMMEDIATE"))
    now = int(time.time())
    db.execute(delete(LoginAttempt).where(LoginAttempt.created_at <= now - WINDOW))
    buckets = [digest("user:" + username), digest("peer:" + peer)]
    for bucket in buckets:
        count = db.scalar(select(func.count()).select_from(LoginAttempt).where(LoginAttempt.bucket == bucket))
        if count >= LIMIT:
            db.commit()
            return False
    db.add_all([LoginAttempt(bucket=b, created_at=now) for b in buckets])
    db.commit()
    return True

def authenticate(db, username, password):
    user = db.scalar(select(User).where(User.username == username))
    try:
        verified = HASHER.verify(user.password_hash if user else DUMMY, password)
    except (VerificationError, InvalidHashError):
        verified = False
    return user if verified and user and user.enabled else None

def new_session(db, user, old_token=None):
    now = int(time.time())
    db.execute(delete(LoginSession).where(LoginSession.expires_at <= now))
    if valid_token(old_token):
        db.execute(delete(LoginSession).where(LoginSession.token_hash == digest(old_token)))
    raw = random_token()
    db.add(LoginSession(token_hash=digest(raw), user_id=user.id, expires_at=now + TTL, csrf_token=random_token()))
    db.commit()
    return raw

import hashlib
import hmac
import os
import secrets
import string
from datetime import datetime, timedelta, timezone

from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from models import LoginCode

CODE_LENGTH = 6
CODE_TTL = timedelta(minutes=5)
MAX_WRONG_ATTEMPTS = 3
MAX_CODES = 3
WINDOW = timedelta(minutes=15)

SECRET = os.environ["CODE_SECRET"].encode()

class TooManyRequests(Exception):
    pass


def generate_verification_code() -> str:
    return "".join(secrets.choice(string.digits) for _ in range(CODE_LENGTH))


def issue_code(db: Session, email: str) -> str:
    email = email.strip().lower()
    now = datetime.now(timezone.utc)
    sent = db.scalar(
        select(func.count())
        .select_from(LoginCode)
        .where(LoginCode.email == email, LoginCode.created_at > now - WINDOW)
    )
    if sent >= MAX_CODES:
        raise TooManyRequests("Too many requests. Please try again later.")

    db.execute(
        update(LoginCode)
        .where(LoginCode.email == email, LoginCode.used_at.is_(None))
        .values(used_at=now)
    )

    code = generate_verification_code()
    code_hash = hmac.new(SECRET, f"{email}:{code}".encode(), hashlib.sha256).hexdigest()

    db.add(LoginCode(email=email, code_hash=code_hash, expires_at=now + CODE_TTL))
    db.commit()
    return code


def verify_code(db: Session, email: str, submitted_code: str) -> bool:
    email = email.strip().lower()
    submitted_code = submitted_code.strip()
    now = datetime.now(timezone.utc)

    record = db.scalar(
        select(LoginCode)
        .where(LoginCode.email == email, LoginCode.used_at.is_(None))
        .order_by(LoginCode.id.desc())
        .limit(1)
        .with_for_update()
    )
    if not record:
        return False

    if now > record.expires_at or record.attempts >= MAX_WRONG_ATTEMPTS:
        return False

    submitted_hash = hmac.new(SECRET, f"{email}:{submitted_code}".encode(), hashlib.sha256).hexdigest()
    if hmac.compare_digest(record.code_hash, submitted_hash):
        record.used_at = now
        db.commit()
        return True

    record.attempts += 1
    db.commit()
    return False
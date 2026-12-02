import hashlib
import hmac
import os
import secrets
import threading
from datetime import datetime, timedelta, timezone

ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
CODE_LENGTH = 6
CODE_TTL = timedelta(minutes=5)
MAX_WRONG_ATTEMPTS = 3
MAX_CODES = 3
WINDOW = timedelta(minutes=15)

SECRET = os.environ["CODE_SECRET"].encode()

codes = {} # email -> {"hash", "expires_at", "wrong_attempts"} (HMAC hash koda, vrijeme isteka, broj pogrešnih pokušaja za odredjeni mail)
send_log = {} # email -> [timestamps] (sva prethodna slanja kodova na taj mail u zadnjih 15 minuta) 
lock = threading.Lock()


class TooManyRequests(Exception):
    pass


def generate_verification_code() -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))


def issue_code(email: str) -> str:
    email = email.strip().lower()
    now = datetime.now(timezone.utc)
    with lock:
        recent = [t for t in send_log.get(email, []) if now - t < WINDOW] # uzima vremena slanja kodova unnutar 15 minuta, ako je proslo vise od 15 minuta brise se iz memorije
        if len(recent) >= MAX_CODES:
            send_log[email] = recent
            raise TooManyRequests("Too many requests. Please try again later.")
        recent.append(now)
        send_log[email] = recent
        code = generate_verification_code()
        code_hash = hmac.new(SECRET, f"{email}:{code}".encode(), hashlib.sha256).hexdigest()
        codes[email] = {
            "hash": code_hash,
            "expires_at": now + CODE_TTL,
            "wrong_attempts": 0,
        }
    return code


def verify_code(email: str, submitted_code: str) -> bool:
    email = email.strip().lower()
    submitted_code = submitted_code.strip().upper()
    with lock:
        record = codes.get(email) 
        if not record: #ako nema koda za taj mail, vraca False
            return False

        if datetime.now(timezone.utc) > record["expires_at"]: #ako je kod isteko, brise se iz memorije i vraca False
            del codes[email]
            return False

        submitted_hash = hmac.new(SECRET, f"{email}:{submitted_code}".encode(), hashlib.sha256).hexdigest()
        if hmac.compare_digest(record["hash"], submitted_hash): #usporedjuje hash koda koji je poslan mailom i hash koda koji je korisnik poslo, ako su isti, brise se iz memorije i vraca True
            del codes[email]
            return True

        record["wrong_attempts"] += 1
        if record["wrong_attempts"] >= MAX_WRONG_ATTEMPTS:
            del codes[email]
        return False
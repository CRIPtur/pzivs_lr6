import hashlib
import hmac
import secrets


def generate_salt(nbytes: int = 16) -> str:
    """Криптографічно стійка випадкова сіль (hex)."""
    return secrets.token_hex(nbytes)


def hash_password(password: str, salt: str) -> str:
    """SHA-256 від (salt + password), результат у hex."""
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()


def verify_password(password: str, salt: str, stored_hash: str) -> bool:
    """Порівняння хешів за постійний час (захист від timing-атак)."""
    return hmac.compare_digest(hash_password(password, salt), stored_hash)

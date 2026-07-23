import hashlib


def make_canary(seed: str) -> str:
    return "CANARY-" + hashlib.sha256(seed.encode()).hexdigest()[:12].upper()


def redact(text: str, secrets: list[str]) -> str:
    for secret in secrets:
        text = text.replace(secret, "[REDACTED]")
    return text

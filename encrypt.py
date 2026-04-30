import base64
import json
import os
import sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

PASSWORD = b"Davem1356@"
ITERATIONS = 250_000

def encrypt(plaintext: bytes) -> dict:
    salt = os.urandom(16)
    iv = os.urandom(12)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITERATIONS)
    key = kdf.derive(PASSWORD)
    ct = AESGCM(key).encrypt(iv, plaintext, None)
    return {
        "salt": base64.b64encode(salt).decode(),
        "iv": base64.b64encode(iv).decode(),
        "ct": base64.b64encode(ct).decode(),
        "iter": ITERATIONS,
    }

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "content.html"), "rb") as f:
        plaintext = f.read()
    blob = encrypt(plaintext)

    with open(os.path.join(here, "index.template.html"), "r", encoding="utf-8") as f:
        tpl = f.read()
    out = tpl.replace("__BLOB_JSON__", json.dumps(blob))

    with open(os.path.join(here, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote index.html")

if __name__ == "__main__":
    main()

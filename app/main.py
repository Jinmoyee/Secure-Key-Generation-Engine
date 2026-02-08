from fastapi import FastAPI
import uuid
from app.keygen import generate_ecc_key
from app.storage import encrypt_key

app = FastAPI()

KEY_DB = {}

@app.post("/internal/generate/ecc")
def generate():
    priv, pub = generate_ecc_key()

    key_id = str(uuid.uuid4())

    KEY_DB[key_id] = {
        "private": encrypt_key(priv),
        "public": pub
    }

    return {
        "key_id": key_id,
        "public_key": pub.decode()
    }

from cryptography.fernet import Fernet

MASTER_KEY = Fernet.generate_key()  # later load from env or TPM
cipher = Fernet(MASTER_KEY)

def encrypt_key(data: bytes):
    return cipher.encrypt(data)

def decrypt_key(data: bytes):
    return cipher.decrypt(data)

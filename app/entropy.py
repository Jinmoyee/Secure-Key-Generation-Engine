import os

def get_secure_random(n=32):
    return os.urandom(n)

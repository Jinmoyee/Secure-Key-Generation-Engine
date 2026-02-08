import oqs

def generate_kyber():
    kem = oqs.KeyEncapsulation("Kyber768")
    public_key = kem.generate_keypair()
    secret_key = kem.export_secret_key()
    return public_key, secret_key

# test_pqc_core.py

from core.crypto_provider.provider_registry import ProviderRegistry
from core.pqc_provider.pqc_provider import PQCProvider


def test_pqc():
    print("\n[+] Initializing Provider Registry...")
    registry = ProviderRegistry()

    print("[+] Registering PQC Provider...")
    registry.register(PQCProvider())

    print("[+] Testing KYBER key generation...")
    pub_k, priv_k = registry.generate_key("kyber")

    print("KYBER Public Key Length:", len(pub_k))
    print("KYBER Private Key Length:", len(priv_k))

    print("\n[+] Testing DILITHIUM key generation...")
    pub_d, priv_d = registry.generate_key("dilithium")

    print("DILITHIUM Public Key Length:", len(pub_d))
    print("DILITHIUM Private Key Length:", len(priv_d))

    print("\n✅ PQC CORE WORKING SUCCESSFULLY")


if __name__ == "__main__":
    test_pqc()

# core/pqc_provider/kyber_engine.py

import oqs


class KyberEngine:
    """
    Kyber PQC Key Encapsulation Engine.
    Responsible ONLY for generating Kyber keypairs.
    """

    DEFAULT_ALGORITHM = "Kyber768"

    def __init__(self, algorithm: str = None):
        self.algorithm = algorithm or self.DEFAULT_ALGORITHM

        # Validate algorithm exists in liboqs
        if self.algorithm not in oqs.get_enabled_kem_mechanisms():
            raise ValueError(f"Kyber algorithm '{self.algorithm}' not available in liboqs")

    def generate_keypair(self):
        """
        Generates a Kyber public/private keypair.

        Returns:
            (public_key: bytes, private_key: bytes)
        """
        kem = oqs.KeyEncapsulation(self.algorithm)

        public_key = kem.generate_keypair()
        private_key = kem.export_secret_key()

        return public_key, private_key

# core/pqc_provider/dilithium_engine.py

import oqs


class DilithiumEngine:
    """
    Dilithium PQC Signature Engine.
    Responsible ONLY for generating signature keypairs.
    """

    DEFAULT_ALGORITHM = "Dilithium2"

    def __init__(self, algorithm: str = None):
        self.algorithm = algorithm or self.DEFAULT_ALGORITHM

        # Validate algorithm exists in liboqs
        if self.algorithm not in oqs.get_enabled_sig_mechanisms():
            raise ValueError(f"Dilithium algorithm '{self.algorithm}' not available in liboqs")

    def generate_keypair(self):
        """
        Generates a Dilithium public/private keypair.

        Returns:
            (public_key: bytes, private_key: bytes)
        """
        sig = oqs.Signature(self.algorithm)

        public_key = sig.generate_keypair()
        private_key = sig.export_secret_key()

        return public_key, private_key

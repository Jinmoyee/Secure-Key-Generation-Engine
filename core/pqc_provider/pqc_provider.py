# core/pqc_provider/pqc_provider.py

from typing import Dict, Any, Tuple

from core.crypto_provider.provider_interface import CryptoProviderInterface
from .kyber_engine import KyberEngine
from .dilithium_engine import DilithiumEngine


class PQCProvider(CryptoProviderInterface):
    """
    Post-Quantum Crypto Provider.

    Acts as a router between:
        - KyberEngine (KEM)
        - DilithiumEngine (Signatures)

    This provider will be registered inside ProviderRegistry.
    """

    def __init__(self):
        # Initialize engines
        self._kyber = KyberEngine()
        self._dilithium = DilithiumEngine()

        # Map algorithms to engines
        self._algorithm_map = {
            "kyber": self._kyber,
            "kyber768": self._kyber,
            "dilithium": self._dilithium,
            "dilithium2": self._dilithium,
        }

    # ------------------------------------------------------------------
    # Interface Implementation
    # ------------------------------------------------------------------

    def name(self) -> str:
        return "pqc"

    def supported_algorithms(self) -> list:
        return list(self._algorithm_map.keys())

    def generate_key(
        self,
        algorithm: str,
        options: Dict[str, Any] = None
    ) -> Tuple[bytes, bytes]:
        """
        Generate a PQC keypair.

        Args:
            algorithm: kyber / dilithium
            options: optional parameters (future use)

        Returns:
            (public_key, private_key)
        """

        algo = algorithm.lower()

        if algo not in self._algorithm_map:
            raise ValueError(f"PQC algorithm '{algorithm}' not supported")

        engine = self._algorithm_map[algo]

        # Engines always expose generate_keypair()
        public_key, private_key = engine.generate_keypair()

        return public_key, private_key

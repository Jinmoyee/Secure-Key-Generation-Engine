# core/crypto_provider/provider_interface.py

from abc import ABC, abstractmethod
from typing import Dict, Any, Tuple


class CryptoProviderInterface(ABC):
    """
    Base interface for all crypto providers.

    Every provider (PQC, ECC, AES, etc.)
    must implement these methods.
    """

    @abstractmethod
    def name(self) -> str:
        """
        Returns provider name.
        Example: 'pqc', 'classical'
        """
        pass

    @abstractmethod
    def supported_algorithms(self) -> list:
        """
        Returns list of supported algorithms.
        Example: ['kyber', 'dilithium']
        """
        pass

    @abstractmethod
    def generate_key(self, algorithm: str, options: Dict[str, Any] = None) -> Tuple[bytes, bytes]:
        """
        Generate a keypair.

        Returns:
            (public_key, private_key)
        """
        pass

# core/crypto_provider/provider_registry.py

from typing import Dict
from .provider_interface import CryptoProviderInterface


class ProviderRegistry:
    """
    Registry for all crypto providers.

    Responsible for:
    - registering providers
    - resolving provider by algorithm
    """

    def __init__(self):
        self._providers: Dict[str, CryptoProviderInterface] = {}
        self._algorithm_map: Dict[str, CryptoProviderInterface] = {}

    def register(self, provider: CryptoProviderInterface):
        """
        Register a provider and map its algorithms.
        """
        name = provider.name()

        if name in self._providers:
            raise ValueError(f"Provider '{name}' already registered")

        self._providers[name] = provider

        # Map algorithms to this provider
        for algo in provider.supported_algorithms():
            self._algorithm_map[algo.lower()] = provider

    def get_provider_for_algorithm(self, algorithm: str) -> CryptoProviderInterface:
        """
        Resolve which provider handles this algorithm.
        """
        algo = algorithm.lower()

        if algo not in self._algorithm_map:
            raise ValueError(f"No provider registered for algorithm '{algorithm}'")

        return self._algorithm_map[algo]

    def generate_key(self, algorithm: str, options: dict = None):
        """
        High-level generate call used by key_orchestrator.
        """
        provider = self.get_provider_for_algorithm(algorithm)
        return provider.generate_key(algorithm, options or {})

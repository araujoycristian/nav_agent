from abc import ABC, abstractmethod
from typing import Any


class BaseCollector(ABC):
    """Clase base abstracta para todos los 'Collectors'."""

    @abstractmethod
    def collect(self, **kwargs: Any) -> dict[str, Any]:
        """
        Método principal para iniciar la recolección de datos.

        Debe ser implementado por cada subclase.

        Args:
            **kwargs: Argumentos específicos para el collector (ej. url, api_key, etc.).

        Returns:
            Un diccionario con los datos recolectados.
        """
        pass

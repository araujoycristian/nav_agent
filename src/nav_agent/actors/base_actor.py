from abc import ABC, abstractmethod
from typing import Any


class BaseActor(ABC):
    """Clase base abstracta para todos los 'Actors'."""

    @abstractmethod
    def execute(self, **kwargs: Any) -> None:
        """
        Método principal para ejecutar una acción con los datos proporcionados.

        Debe ser implementado por cada subclase.

        Args:
            **kwargs: Argumentos específicos para el actor (ej. input_file, api_endpoint, etc.).
        """
        pass

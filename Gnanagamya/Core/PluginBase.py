"""
PluginBase — Abstract base class for all Gnanagamya plugins.

Every plugin must inherit from PluginBase and implement the Initialize(),
Execute(), and Shutdown() lifecycle methods.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class PluginBase(ABC):
    """Abstract base class that defines the plugin contract.

    Attributes:
        Name (str): Human-readable plugin identifier.
        Version (str): Semantic version of the plugin.
        Enabled (bool): Whether the plugin is active in the pipeline.
    """

    Name: str = "BasePlugin"
    Version: str = "1.0.0"
    Enabled: bool = True

    def __init__(self):
        """Initialize the base plugin state."""
        self._Initialized = False

    @abstractmethod
    def Initialize(self, Config: Dict[str, Any]) -> None:
        """Initialize the plugin with configuration values.

        Args:
            Config: Dictionary of configuration key-value pairs.
        """
        pass

    @abstractmethod
    def Execute(self, Context: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the plugin's primary logic.

        Args:
            Context: Shared context dictionary passed between plugins.

        Returns:
            Updated context dictionary.
        """
        pass

    @abstractmethod
    def Shutdown(self) -> None:
        """Release resources and perform cleanup."""
        pass

    def __repr__(self) -> str:
        return f"<{self.Name} v{self.Version} Enabled={self.Enabled}>"

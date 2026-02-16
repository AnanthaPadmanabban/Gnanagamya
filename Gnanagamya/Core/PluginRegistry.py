"""
PluginRegistry — Central registry for discovering, registering, and
retrieving plugin instances by name.
"""

import logging
from typing import Any, Dict, Optional, Type

from Gnanagamya.Core.PluginBase import PluginBase

Logger = logging.getLogger(__name__)


class PluginRegistry:
    """Manages plugin registration, discovery, and retrieval.

    Plugins are registered by their class Name attribute and can be
    retrieved individually or iterated over in registration order.
    """

    def __init__(self):
        """Initialize an empty registry."""
        self._Plugins: Dict[str, PluginBase] = {}

    def Register(self, PluginClass: Type[PluginBase], Config: Dict[str, Any] = None) -> None:
        """Instantiate and register a plugin.

        Args:
            PluginClass: The plugin class to instantiate and register.
            Config: Optional configuration dictionary passed to Initialize().
        """
        Instance = PluginClass()
        PluginName = Instance.Name

        if PluginName in self._Plugins:
            Logger.warning("Plugin '%s' is already registered — skipping.", PluginName)
            return

        if Config is not None:
            PluginConfig = Config.get(PluginName, {})
            Enabled = PluginConfig.get("Enabled", True)
            Instance.Enabled = Enabled

            if Enabled:
                Instance.Initialize(Config)
                Instance._Initialized = True
                Logger.info("Plugin '%s' initialized successfully.", PluginName)
            else:
                Logger.info("Plugin '%s' is disabled — skipping initialization.", PluginName)
        else:
            Instance.Initialize({})
            Instance._Initialized = True

        self._Plugins[PluginName] = Instance

    def Get(self, Name: str) -> Optional[PluginBase]:
        """Retrieve a registered plugin by name.

        Args:
            Name: The plugin name.

        Returns:
            The plugin instance, or None if not found.
        """
        Plugin = self._Plugins.get(Name)
        if Plugin is None:
            Logger.error("Plugin '%s' not found in registry.", Name)
        return Plugin

    def GetAll(self) -> Dict[str, PluginBase]:
        """Return all registered plugins.

        Returns:
            Dictionary mapping plugin names to instances.
        """
        return dict(self._Plugins)

    def ShutdownAll(self) -> None:
        """Gracefully shut down all registered plugins in reverse order."""
        for Name in reversed(list(self._Plugins.keys())):
            Plugin = self._Plugins[Name]
            if Plugin._Initialized:
                try:
                    Plugin.Shutdown()
                    Logger.info("Plugin '%s' shut down.", Name)
                except Exception as Ex:
                    Logger.error("Error shutting down plugin '%s': %s", Name, Ex)

    def __repr__(self) -> str:
        PluginList = ", ".join(self._Plugins.keys())
        return f"<PluginRegistry [{PluginList}]>"

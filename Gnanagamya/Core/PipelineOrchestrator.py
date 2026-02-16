"""
PipelineOrchestrator — Loads configuration, registers all plugins,
and drives the application lifecycle.
"""

import logging
import sys
from typing import List, Type

from Gnanagamya.Core.PluginBase import PluginBase
from Gnanagamya.Core.PluginRegistry import PluginRegistry
from Gnanagamya.Config.ConfigManager import ConfigManager

Logger = logging.getLogger(__name__)


class PipelineOrchestrator:
    """Top-level orchestrator that wires everything together.

    Responsibilities:
        1. Load application configuration via ConfigManager.
        2. Register and initialize all plugins through the PluginRegistry.
        3. Launch the main execution plugin.
        4. Ensure graceful shutdown of all plugins on exit.
    """

    def __init__(self, ConfigPath: str = "config.yaml"):
        """Create a new orchestrator.

        Args:
            ConfigPath: Path to the YAML configuration file.
        """
        self._ConfigPath = ConfigPath
        self._ConfigManager = ConfigManager(ConfigPath)
        self._Registry = PluginRegistry()

    @property
    def Registry(self) -> PluginRegistry:
        """Expose the plugin registry for external access."""
        return self._Registry

    def RegisterPlugins(self, PluginClasses: List[Type[PluginBase]]) -> None:
        """Register a list of plugin classes with the registry.

        Args:
            PluginClasses: List of PluginBase subclasses to register.
        """
        Config = self._ConfigManager.GetAll()
        for PluginClass in PluginClasses:
            try:
                self._Registry.Register(PluginClass, Config)
            except Exception as Ex:
                Logger.error("Failed to register plugin %s: %s", PluginClass.__name__, Ex)

    def Run(self, EntryPluginName: str = "InteractionPlugin") -> None:
        """Execute the pipeline starting from the entry plugin.

        Args:
            EntryPluginName: Name of the plugin whose Execute() drives the app.
        """
        Logger.info("Gnanagamya pipeline starting...")

        EntryPlugin = self._Registry.Get(EntryPluginName)
        if EntryPlugin is None:
            Logger.critical("Entry plugin '%s' not found. Aborting.", EntryPluginName)
            sys.exit(1)

        if not EntryPlugin.Enabled:
            Logger.critical("Entry plugin '%s' is disabled. Aborting.", EntryPluginName)
            sys.exit(1)

        try:
            Context = {
                "Config": self._ConfigManager.GetAll(),
                "Registry": self._Registry,
            }
            EntryPlugin.Execute(Context)
        except KeyboardInterrupt:
            Logger.info("Interrupted by user.")
        except Exception as Ex:
            Logger.exception("Unhandled error in pipeline: %s", Ex)
        finally:
            self._Registry.ShutdownAll()
            Logger.info("Gnanagamya pipeline stopped.")

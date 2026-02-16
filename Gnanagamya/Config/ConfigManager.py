"""
ConfigManager — Loads YAML configuration and provides typed access,
with support for environment variable overrides for sensitive values.
"""

import os
import logging
from typing import Any, Dict

import yaml

Logger = logging.getLogger(__name__)


class ConfigManager:
    """Loads and manages application configuration from a YAML file.

    Sensitive values (such as API keys) should be stored in environment
    variables or a .env file—**never committed to source control**.
    The config.yaml can reference environment variables using the
    ``${ENV_VAR_NAME}`` syntax, which this manager resolves at load time.
    """

    def __init__(self, ConfigPath: str = "config.yaml"):
        """Load configuration from the given YAML file.

        Args:
            ConfigPath: Path to the YAML configuration file.
        """
        self._ConfigPath = ConfigPath
        self._Data: Dict[str, Any] = {}
        self._Load()

    def _Load(self) -> None:
        """Read and parse the YAML file, resolving env-var placeholders."""
        try:
            with open(self._ConfigPath, "r", encoding="utf-8") as File:
                RawData = yaml.safe_load(File) or {}
            self._Data = self._ResolveEnvVars(RawData)
            Logger.info("Configuration loaded from '%s'.", self._ConfigPath)
        except FileNotFoundError:
            Logger.warning("Config file '%s' not found — using defaults.", self._ConfigPath)
        except yaml.YAMLError as Ex:
            Logger.error("Error parsing config file: %s", Ex)

    def _ResolveEnvVars(self, Data: Any) -> Any:
        """Recursively replace ${VAR} placeholders with environment values."""
        if isinstance(Data, str):
            if Data.startswith("${") and Data.endswith("}"):
                EnvKey = Data[2:-1]
                Value = os.environ.get(EnvKey, "")
                if not Value:
                    Logger.warning("Environment variable '%s' is not set.", EnvKey)
                return Value
            return Data
        elif isinstance(Data, dict):
            return {Key: self._ResolveEnvVars(Val) for Key, Val in Data.items()}
        elif isinstance(Data, list):
            return [self._ResolveEnvVars(Item) for Item in Data]
        return Data

    def Get(self, Key: str, Default: Any = None) -> Any:
        """Get a top-level configuration value.

        Args:
            Key: Configuration key.
            Default: Fallback value if the key is missing.

        Returns:
            The configuration value.
        """
        return self._Data.get(Key, Default)

    def GetAll(self) -> Dict[str, Any]:
        """Return the entire configuration dictionary."""
        return dict(self._Data)

    def __repr__(self) -> str:
        return f"<ConfigManager source='{self._ConfigPath}' keys={list(self._Data.keys())}>"

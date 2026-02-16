"""
Main.py — Entry point for the Gnanagamya AI Robot Assistant.

Usage:
    python Main.py
    python Main.py --config path/to/config.yaml
"""

import argparse
import logging
import sys

from Gnanagamya.Core.PipelineOrchestrator import PipelineOrchestrator
from Gnanagamya.Plugins.SpeechPlugin import SpeechPlugin
from Gnanagamya.Plugins.DetectionPlugin import DetectionPlugin
from Gnanagamya.Plugins.ConversationPlugin import ConversationPlugin
from Gnanagamya.Plugins.InteractionPlugin import InteractionPlugin


def SetupLogging(Level: str = "INFO", Format: str = None) -> None:
    """Configure the root logger."""
    LogFormat = Format or "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    logging.basicConfig(level=getattr(logging, Level, logging.INFO), format=LogFormat)


def Main() -> None:
    """Parse arguments, build the pipeline, and run."""
    Parser = argparse.ArgumentParser(description="Gnanagamya AI Robot Assistant")
    Parser.add_argument(
        "--config",
        type=str,
        default="config.yaml",
        help="Path to the YAML configuration file (default: config.yaml)",
    )
    Args = Parser.parse_args()

    # Bootstrap orchestrator
    Orchestrator = PipelineOrchestrator(ConfigPath=Args.config)

    # Configure logging from config
    LogConfig = Orchestrator._ConfigManager.Get("Logging", {})
    SetupLogging(
        Level=LogConfig.get("Level", "INFO"),
        Format=LogConfig.get("Format"),
    )

    # Register all built-in plugins (order matters for initialization)
    Orchestrator.RegisterPlugins([
        SpeechPlugin,
        DetectionPlugin,
        ConversationPlugin,
        InteractionPlugin,
    ])

    # Run the pipeline
    Orchestrator.Run(EntryPluginName="InteractionPlugin")


if __name__ == "__main__":
    Main()

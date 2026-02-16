"""Core framework: plugin base class, registry, and pipeline orchestrator."""

from Gnanagamya.Core.PluginBase import PluginBase
from Gnanagamya.Core.PluginRegistry import PluginRegistry
from Gnanagamya.Core.PipelineOrchestrator import PipelineOrchestrator

__all__ = ["PluginBase", "PluginRegistry", "PipelineOrchestrator"]

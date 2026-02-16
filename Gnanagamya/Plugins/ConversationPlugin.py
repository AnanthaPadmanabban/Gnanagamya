"""
ConversationPlugin — DialoGPT-based conversational response generation.

Wraps the Hugging Face DialoGPT model to produce text responses,
preserving the exact same generation logic from the original code.py.
"""

import logging
import warnings
from typing import Any, Dict

from Gnanagamya.Core.PluginBase import PluginBase

Logger = logging.getLogger(__name__)

# Suppress non-critical HuggingFace warnings (same as original code)
warnings.filterwarnings("ignore", category=FutureWarning, module="huggingface_hub")


class ConversationPlugin(PluginBase):
    """Plugin for generating conversational responses via DialoGPT.

    Provides:
        - GetResponse(Text): Generate a reply to user input.
    """

    Name = "ConversationPlugin"
    Version = "1.0.0"

    def __init__(self):
        super().__init__()
        self._Tokenizer = None
        self._Model = None

    def Initialize(self, Config: Dict[str, Any]) -> None:
        """Load the DialoGPT tokenizer and model.

        Args:
            Config: Should contain 'ConversationPlugin.ModelName' and
                    'ConversationPlugin.Device'.
        """
        from transformers import AutoModelForCausalLM, AutoTokenizer
        import torch

        ConvConfig = Config.get("ConversationPlugin", {})
        ModelName = ConvConfig.get("ModelName", "Microsoft/DialoGPT-medium")
        Device = ConvConfig.get("Device", "cuda" if torch.cuda.is_available() else "cpu")

        self._Tokenizer = AutoTokenizer.from_pretrained(ModelName, padding_side="left")
        self._Model = AutoModelForCausalLM.from_pretrained(ModelName).to(Device)
        self._Device = Device

        Logger.info("DialoGPT model '%s' loaded on '%s'.", ModelName, Device)

    def Execute(self, Context: Dict[str, Any]) -> Dict[str, Any]:
        """Not used directly — call GetResponse() instead."""
        return Context

    def GetResponse(self, Text: str) -> str:
        """Generate a conversational response using DialoGPT.

        Args:
            Text: The user's input text.

        Returns:
            Generated response string.
        """
        Inputs = self._Tokenizer.encode(
            Text + self._Tokenizer.eos_token, return_tensors="pt"
        ).to(self._Device)

        ResponseIds = self._Model.generate(
            Inputs,
            max_length=50,
            do_sample=True,
            top_k=40,
            top_p=0.9,
            pad_token_id=self._Tokenizer.eos_token_id,
        )

        Response = self._Tokenizer.decode(
            ResponseIds[:, Inputs.shape[-1]:][0],
            skip_special_tokens=True,
        )
        return Response

    def Shutdown(self) -> None:
        """Release model and tokenizer."""
        self._Model = None
        self._Tokenizer = None
        Logger.info("Conversation model released.")

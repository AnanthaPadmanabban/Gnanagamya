"""
SpeechPlugin — Handles text-to-speech output and voice input recognition.

Wraps pyttsx3 (TTS) and SpeechRecognition to provide Speak() and Listen()
methods with the exact same logic as the original code.py.
"""

import logging
from typing import Any, Dict

import pyttsx3
import speech_recognition as sr

from Gnanagamya.Core.PluginBase import PluginBase

Logger = logging.getLogger(__name__)


class SpeechPlugin(PluginBase):
    """Plugin for speech synthesis and voice recognition.

    Provides:
        - Speak(Text): Convert text to audible speech.
        - Listen(): Capture and transcribe microphone input.
    """

    Name = "SpeechPlugin"
    Version = "1.0.0"

    def __init__(self):
        super().__init__()
        self._Engine = None
        self._Recognizer = None

    def Initialize(self, Config: Dict[str, Any]) -> None:
        """Initialize the TTS engine and speech recognizer."""
        self._Recognizer = sr.Recognizer()
        self._Engine = pyttsx3.init()
        Logger.info("Speech engine and recognizer initialized.")

    def Execute(self, Context: Dict[str, Any]) -> Dict[str, Any]:
        """Not used directly — call Speak() or Listen() instead."""
        return Context

    def Speak(self, Text: str) -> None:
        """Robot's text-to-speech response.

        Args:
            Text: The text to speak aloud.
        """
        self._Engine.say(Text)
        self._Engine.runAndWait()

    def Listen(self) -> str:
        """Listen for voice input from the user.

        Returns:
            Transcribed text, or an error message if recognition fails.
        """
        with sr.Microphone() as Source:
            print("Listening for a question or command...")
            Audio = self._Recognizer.listen(Source)
            try:
                return self._Recognizer.recognize_google(Audio)
            except sr.UnknownValueError:
                return "Could not understand audio"
            except sr.RequestError:
                return "Error in request"

    def Shutdown(self) -> None:
        """Release speech engine resources."""
        if self._Engine is not None:
            self._Engine.stop()
        Logger.info("Speech engine stopped.")

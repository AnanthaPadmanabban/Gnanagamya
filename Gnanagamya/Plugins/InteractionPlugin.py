"""
InteractionPlugin — Main application loop that orchestrates detection,
speech, and conversation plugins.

This is the entry-point plugin executed by the PipelineOrchestrator.
It preserves the exact same interaction flow as the original code.py:
detect_and_interact().
"""

import logging
from typing import Any, Dict

import cv2

from Gnanagamya.Core.PluginBase import PluginBase

Logger = logging.getLogger(__name__)


class InteractionPlugin(PluginBase):
    """Orchestrates the real-time detect-and-interact loop.

    On each video frame:
        1. Run YOLO detection via DetectionPlugin.
        2. If a person is detected, greet and start voice conversation.
        3. Use ConversationPlugin to generate a response.
        4. Speak the response via SpeechPlugin.
        5. If no person but other objects, announce what is seen.
    """

    Name = "InteractionPlugin"
    Version = "1.0.0"

    def __init__(self):
        super().__init__()
        self._SpeechPlugin = None
        self._DetectionPlugin = None
        self._ConversationPlugin = None

    def Initialize(self, Config: Dict[str, Any]) -> None:
        """Nothing to initialize — plugins are resolved at execute time."""
        Logger.info("InteractionPlugin ready.")

    def Execute(self, Context: Dict[str, Any]) -> Dict[str, Any]:
        """Run the main detect-and-interact loop.

        Args:
            Context: Must contain 'Registry' with registered plugins.

        Returns:
            Updated context dictionary.
        """
        Registry = Context["Registry"]
        self._SpeechPlugin = Registry.Get("SpeechPlugin")
        self._DetectionPlugin = Registry.Get("DetectionPlugin")
        self._ConversationPlugin = Registry.Get("ConversationPlugin")

        self._DetectAndInteract()
        return Context

    def _DetectAndInteract(self) -> None:
        """Main function for object detection and interaction.

        Mirrors the original detect_and_interact() from code.py exactly.
        """
        Cap = cv2.VideoCapture(0)
        PersonDetected = False

        while Cap.isOpened():
            Ret, Frame = Cap.read()
            if not Ret:
                break

            Results = self._DetectionPlugin.Detect(Frame)
            DetectedObjects = self._DetectionPlugin.GetDetectedObjects(Results)

            if "person" in DetectedObjects:
                if not PersonDetected:
                    self._SpeechPlugin.Speak("Hello! How can I help you?")
                    print("Gnanagamya: Hello! How can I help you?")
                    PersonDetected = True

                UserInput = self._SpeechPlugin.Listen()
                print(f"User asked: {UserInput}")

                if "stop" in UserInput.lower():
                    self._SpeechPlugin.Speak("Goodbye!")
                    break

                Response = self._ConversationPlugin.GetResponse(UserInput)
                print(f"Gnanagamya says: {Response}")
                self._SpeechPlugin.Speak(Response)
            else:
                if DetectedObjects:
                    ObjectsSeen = ", ".join(DetectedObjects)
                    print(f"Gnanagamya sees: {ObjectsSeen}")
                    self._SpeechPlugin.Speak(f"Gnanagamya sees: {ObjectsSeen}")
                PersonDetected = False

            AnnotatedFrame = Results[0].plot() if hasattr(Results[0], "plot") else Frame
            cv2.imshow("Object Detection", AnnotatedFrame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        Cap.release()
        cv2.destroyAllWindows()

    def Shutdown(self) -> None:
        """Clean up references."""
        self._SpeechPlugin = None
        self._DetectionPlugin = None
        self._ConversationPlugin = None
        Logger.info("InteractionPlugin shut down.")

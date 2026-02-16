"""
DetectionPlugin — YOLO-based real-time object detection.

Wraps the Ultralytics YOLO model to detect objects in video frames,
preserving the exact same detection logic from the original code.py.
"""

import logging
from typing import Any, Dict, List

from Gnanagamya.Core.PluginBase import PluginBase

Logger = logging.getLogger(__name__)


class DetectionPlugin(PluginBase):
    """Plugin for YOLO object detection on video frames.

    Provides:
        - Detect(Frame): Run inference on a single frame.
        - GetDetectedObjects(Results): Extract human-readable labels.
    """

    Name = "DetectionPlugin"
    Version = "1.0.0"

    def __init__(self):
        super().__init__()
        self._Model = None

    def Initialize(self, Config: Dict[str, Any]) -> None:
        """Load the YOLO detection model.

        Args:
            Config: Must contain 'Detection.ModelPath' (default: yolov5su.pt).
        """
        DetectionConfig = Config.get("DetectionPlugin", {})
        ModelPath = DetectionConfig.get("ModelPath", "yolov5su.pt")

        from ultralytics import YOLO
        self._Model = YOLO(ModelPath)
        Logger.info("YOLO model loaded from '%s'.", ModelPath)

    def Execute(self, Context: Dict[str, Any]) -> Dict[str, Any]:
        """Not used directly — call Detect() instead."""
        return Context

    def Detect(self, Frame) -> Any:
        """Run YOLO inference on a single video frame.

        Args:
            Frame: A BGR numpy array (OpenCV frame).

        Returns:
            YOLO Results object.
        """
        return self._Model(Frame)

    def GetDetectedObjects(self, Results) -> List[str]:
        """Extract detected object names from YOLO results.

        Args:
            Results: YOLO Results object from Detect().

        Returns:
            List of detected object label strings.
        """
        DetectedObjects = [
            self._Model.names[int(Det[5])]
            for Det in Results[0].boxes.data.tolist()
        ]
        return DetectedObjects

    def Shutdown(self) -> None:
        """Release the YOLO model."""
        self._Model = None
        Logger.info("Detection model released.")

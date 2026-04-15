from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Target:
    yaw: float
    pitch: float
    area: float
    confidence: float

class Vision:
    def __init__(self):
        self.targets: List[Target] = []

    def find_best_target_yaw(self) -> float:
        """
        Finds the yaw of the target with the largest area (confidence >= 0.8).
        """
        # TODO: Copy your implementation logic from Module 4
        # Note: You are looking at self.targets now
        return 0.0

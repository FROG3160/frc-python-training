from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Target:
    """Mock vision target mirroring PhotonTrackedTarget properties"""
    yaw: float
    pitch: float
    area: float
    confidence: float

def find_best_target(targets: Optional[List[Target]]) -> float:
    """
    Finds the yaw of the target with the largest area, 
    but only if its confidence is >= 0.8.
    
    If no valid targets exist, return 0.0.
    """
    # TODO: Implement the loop to find the best target
    # 1. Handle the case where targets is None or empty
    # 2. Track the 'best_yaw' and 'max_area' found so far
    # 3. Loop through the targets
    # 4. Return the best_yaw
    return 0.0

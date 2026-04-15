from dataclasses import dataclass

@dataclass
class Target:
    """A mock vision target to explore in the REPL."""
    yaw: float
    pitch: float
    area: float
    confidence: float

    def is_valid(self) -> bool:
        return self.confidence >= 0.8

# Instructions:
# 1. Open your terminal.
# 2. Type 'python3 -i object_explorer.py'
# 3. You now have a 'Target' class and a variable 'my_target' to explore!
# 4. Try typing: dir(my_target)
# 5. Try typing: my_target.yaw
# 6. Try typing: my_target.is_valid()

my_target = Target(yaw=10.5, pitch=-2.0, area=15.0, confidence=0.9)
team_name = "FROG 3160"
robot_year = 2026

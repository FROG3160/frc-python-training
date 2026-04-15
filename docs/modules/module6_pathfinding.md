# Module 6: Pathfinding & Automation

Autonomous motion is more than just running a motor for a set time. To move reliably, we use **Pathfinding**.

## 1. PathPlanner
We use a tool called **PathPlanner** to draw paths for the robot. These paths are saved as JSON files in our repository.

## 2. PathfindThenFollow
Instead of just following a static line, our robot can "Pathfind" from its current location to a specific target (like the scoring tower).

## 3. DeferredCommands
Sometimes we don't know the path until the match is happening. We use `DeferredCommand` to calculate the path at the very last second.

```python
# Example of deferred pathfinding
return DeferredCommand(lambda: self.get_pathfinding_command(), self.drive)
```

## Your Task
This module is a research module. 
1. Open `2026-rebuilt/roborio/robotcontainer.py`.
2. Find the `get_pathfinding_command()` method.
3. Use GitHub Copilot (`Ctrl+I` -> `/explain`) to understand how it uses `AutoBuilder.pathfindThenFollowPath`.

!!! info "Next Steps"
    Once you understand pathfinding, you are ready for the **Capstone Challenge**!

# Module 4: The Eyes (Vision Processing)

## Objective
Learn how to process collections of data using **Lists** and **Loops**. You will write the logic to look through a list of vision targets and find the best one to aim at.

## Concepts Covered
1.  **Lists:** Ordered collections of objects (like a list of all targets the camera sees).
2.  **For Loops:** Iterating over every item in a list one by one.
3.  **Find the Best:** Using a loop to keep track of the "best" item found so far (e.g., the largest target).
4.  **Try/Except:** Gracefully handling errors (like if the camera is disconnected).

## 1. Lists & For Loops
In Python, we use square brackets `[]` for lists. We can use a `for` loop to look at each target:
```python
targets = [target1, target2, target3]
for target in targets:
    print(target.yaw)
```

## 2. Handling the "No Targets" Case
Sometimes the camera returns `None` instead of a list. If you try to loop over `None`, your code will crash! We use `try/except` or `if targets is not None` to prevent this.

## Your Task
In `vision_processing.py`, implement the function `find_best_target(targets: list) -> float`:
1.  **Iterate:** Loop through the list of targets.
2.  **Filter:** Ignore targets with a confidence score lower than `0.8`.
3.  **Select:** Out of the remaining targets, find the one with the **largest area**.
4.  **Return:** Return the `yaw` of that largest target.
5.  **Error Handling:** If there are no valid targets or the list is empty, return `0.0`.

## Testing
Verify your vision logic with:
```bash
pytest tests/test_vision.py
```

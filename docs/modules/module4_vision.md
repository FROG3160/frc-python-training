# Module 4: The Eyes (Vision)

To win matches, the robot needs to see! We use cameras and a system called **PhotonVision** to detect AprilTags and game pieces.

## 1. Dealing with Lists
The camera doesn't just see one thing; it sees a **list** of targets. To find the one we want, we have to loop through that list.

```python
for target in targets:
    if target.area > best_area:
        best_target = target
```

## 2. Filtering for Quality
Not everything the camera sees is "real". Sometimes it's a reflection or a light in the distance. We use a **Confidence Score** to filter out the noise. We only trust targets with a score of `0.8` or higher.

## Assignment: Target Hunter
You will be given a list of mock targets. Your job is to:
1.  Loop through the list.
2.  Ignore anything with low confidence.
3.  Return the `yaw` (the horizontal angle) of the largest target.

[Accept the Module 4 Assignment on GitHub Classroom](https://classroom.github.com/a/example_link)

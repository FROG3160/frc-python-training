# Module 2: The Muscle (Subsystems & Objects)

## Objective
In this module, you move from writing simple math functions to building a **Robot Subsystem**. You will learn how to use classes to represent hardware and how FROGlib makes our robot "talk" to the dashboard.

## 1. Classes vs. Objects (The Blueprint Concept)
In Python, a **Class** is just a blueprint. It doesn't actually *do* anything until you **instantiate** it.

- **Class (Blueprint):** `MockMotor`. It describes that a motor has a speed and a `set()` method.
- **Object (Instance):** `self.motor`. This is the actual motor "bolted" onto your intake. 

```python
# This is how you create (instantiate) an object from a class:
self.motor = MockMotor()
```

## 2. Why FROGSubsystem?
In the `2026-rebuilt` project, we don't use standard WPILib subsystems. We use **FROGSubsystem** from our `FROGlib` library.
- **Automatic Logging:** By inheriting from `FROGSubsystem`, your component is automatically tracked by the robot.
- **Telemetry Decorators:** Notice the `@FROGSubsystem.telemetry()` above `get_speed()`. This one line of code ensures that our dashboard (AdvantageScope) can graph the motor speed without us writing any extra code!

## 3. Your Task
Open `intake.py` and follow the `TODO` markers:
1.  **Instantiate the motor:** In the `__init__` method, create your motor object.
2.  **Access the object:** In the `run()` and `stop()` methods, you must talk to the motor object you created using `self.motor.method_name()`.
3.  **Telemetry:** Ensure `get_speed()` returns the value from the motor so the telemetry decorator can find it.

## Testing
Verify your implementation with:
```bash
pytest tests/test_intake.py
```
*(Note: Since we are using FROGlib, the dev container is already configured to have FROGlib installed and ready to go!)*

# Telemetry & AdvantageScope

To understand what our robot is "thinking," we use **Telemetry**. This is the process of sending data from the robot to our computer so we can graph it.

## 1. AdvantageScope
We use **AdvantageScope** as our primary tool for viewing telemetry. It allows us to:
- Graph motor speeds and voltages.
- View the robot's position on a virtual field.
- Watch 3D animations of the robot's mechanisms.

## 2. Using @telemetry
In your assignments, you have used the `@FROGSubsystem.telemetry()` decorator. This automatically sends your data to **NetworkTables**, which AdvantageScope can read.

### How to view your data:
1.  Run the robot simulation: `python3 -m robotpy sim`.
2.  Open AdvantageScope.
3.  Click on the **"NetworkTables"** source.
4.  Find the `FROGSubsystems` folder.
5.  Drag your value (e.g., `Intake/Speed`) into a graph.

!!! tip "AdvantageScope Pro-Tip"
    You can save your "Layout" in AdvantageScope so you don't have to drag the graphs every time you restart the simulation!

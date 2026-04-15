# Module 1.1: Everything is an Object

## Objective
Prove to yourself that **everything** in Python is an object by using the Python Shell (REPL).

## Instructions
1.  Open the terminal in VS Code.
2.  Run the object explorer script in "interactive mode":
    ```bash
    python3 -i object_explorer.py
    ```
3.  You will see the `>>>` prompt. You are now "inside" the script.
4.  **Explore the Target:**
    - Type `my_target` and hit enter.
    - Type `dir(my_target)` to see its "backpack" of methods.
    - Type `my_target.is_valid()` to run its logic.
5.  **Explore a String:**
    - Type `dir(team_name)`.
    - Try running `team_name.split(" ")`.
6.  **Explore a Number:**
    - Type `dir(robot_year)`.
    - Type `robot_year.bit_length()`.

## Assignment
To pass this module, find a method in `dir(my_target)` that we *didn't* write ourselves but that Python provides for all data classes (Hint: look for things starting with `__`). 

Type `exit()` when you are done.

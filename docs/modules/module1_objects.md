# Module 1.1: Everything is an Object

In many languages, numbers and text are "simple" things. In Python, **everything is an object**. This means every piece of data has its own "backpack" full of tools (methods) and info (attributes).

## 1. Entering the "Lab" (The REPL)
The easiest way to prove this is to use the **Python REPL** (Read-Eval-Print Loop). It's an interactive shell where you can talk to Python live.

1.  Open your terminal in VS Code.
2.  Type `python3` (or `python` on Windows) and hit Enter.
3.  You should see `>>>`. You are now inside the Python brain.

## 2. Probing a String
Let's look at a simple string: `"frog"`.
Type this into the shell:
```python
name = "frog"
dir(name)
```
The `dir()` function is like an X-ray. It shows you everything inside the object. You'll see a huge list of methods! 

### Try these:
```python
name.upper()    # Returns "FROG"
name.replace("f", "F") # Returns "Frog"
name.__len__()  # Returns 4 (this is how len(name) actually works!)
```

## 3. Even Numbers are Objects
In Python, even a number like `3160` is an object.
```python
number = 3160
dir(number)
```
You'll see things like `as_integer_ratio()`. Numbers have methods!

## 4. Why this matters for FRC
When you get a target from our camera, it's an object. When you talk to a motor, it's an object. 
By understanding that everything is an object, you'll know that if you have a variable named `target`, you can probably type `target.` and wait for VS Code to show you the "tools" inside its backpack.

!!! activity "Assignment: The Object Explorer"
    1. Open the [Module 1.1 Template](https://classroom.github.com/a/example_link).
    2. Run `python3 -i object_explorer.py`.
    3. Find a method in `dir(my_target)` that we *didn't* write ourselves but that Python provides for all data classes (Hint: look for things starting with `__`). 
    4. Type `exit()` when you are done.

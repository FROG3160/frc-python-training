def calculate_motor_output(joystick_input: float, deadband: float) -> float:
    """
    Calculates motor output with a deadband.
    If the input is smaller than the deadband, output 0.
    Otherwise, return the input.
    """
    # BUG: This logic is slightly wrong. Can you find it with a breakpoint?
    if joystick_input > deadband:
        result = joystick_input
    else:
        result = 0.5 # Should be 0.0!
        
    return result

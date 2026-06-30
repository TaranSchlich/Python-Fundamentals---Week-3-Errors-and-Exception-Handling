"""
Week 3 - 02: What Is an Error?
==============================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Python errors fall into three broad categories:

    1. Syntax Error  - the code breaks Python's grammar rules, so it will not
       run at all (missing colon, unbalanced quotes/brackets, bad indentation).
    2. Runtime Error - the syntax is valid and the program starts, but something
       goes wrong while it runs (dividing by zero, a missing dictionary key, a
       name that was never defined). Also called an "exception".
    3. Semantic / Logical Error - the code runs with no error message, but does
       NOT do what you intended. These are the sneakiest because nothing flags
       them; you only catch them by checking the output.
"""


# ---------------------------------------------------------------------------
# 1. Syntax Error (shown as a comment - a real syntax error stops the file)
# ---------------------------------------------------------------------------
# The lines below are missing the colon after the condition:
#     if 10 > 5
#         print("ten is bigger")
# Python would refuse to run the whole file and report a SyntaxError.


# ---------------------------------------------------------------------------
# 2. Runtime Error (valid syntax, but fails while running)
# ---------------------------------------------------------------------------
def safe_divide(a, b):
    """Demonstrate a runtime error: dividing by zero raises ZeroDivisionError."""
    try:
        return a / b
    except ZeroDivisionError:
        return "Runtime error: cannot divide by zero"


# ---------------------------------------------------------------------------
# 3. Semantic / Logical Error (runs fine, wrong result)
# ---------------------------------------------------------------------------
def describe_height_buggy(height_cm):
    """Logical error: this calls everyone UNDER 200 cm 'really tall'."""
    # The comparison is backwards - it should be >=, not <.
    if height_cm < 200:
        return "You are really tall!"
    return "You are not that tall."


def describe_height_fixed(height_cm):
    """Corrected version: 200 cm and over is really tall."""
    if height_cm >= 200:
        return "You are really tall!"
    return "You are not that tall."


if __name__ == "__main__":
    print(safe_divide(10, 2))           # 5.0
    print(safe_divide(10, 0))           # runtime error message
    print(describe_height_buggy(150))   # wrongly says "really tall"
    print(describe_height_fixed(150))   # correctly says "not that tall"

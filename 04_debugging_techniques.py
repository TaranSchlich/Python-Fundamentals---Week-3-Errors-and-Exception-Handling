"""
Week 3 - 04: Debugging Techniques
=================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Debugging is the process of finding and fixing errors. Techniques from this
module:

    - Read the error message first - it usually names the type, the line, and a
      short description of what went wrong.
    - Isolate the problem - comment out lines and re-run, or start in the middle
      of the code and work up and down, testing one line at a time, until you
      find the line that breaks.
    - Print debugging - add temporary print() statements to see the actual
      values of variables as the program runs.
    - try / except - catch an expected error so the program can handle it
      gracefully instead of crashing.

A note on online resources and generative AI: Stack Overflow and tools like
GenAI are useful, but you should understand any solution before you use it.
Copying code you do not understand just hides the bug; debugging is a core
skill to learn, not to outsource.
"""


# ---------------------------------------------------------------------------
# Print debugging: watch a value change to understand what the code is doing
# ---------------------------------------------------------------------------
def running_total(numbers, debug=False):
    """Add up a list of numbers. Set debug=True to trace the running total."""
    total = 0
    for number in numbers:
        total = total + number
        if debug:
            # Temporary trace - shows the total after each number is added.
            print(f'  [debug] added {number}, total is now {total}')
    return total


# ---------------------------------------------------------------------------
# try / except: handle a bad input instead of crashing
# ---------------------------------------------------------------------------
def to_int(text):
    """Convert text to an int, or return None if it isn't a valid number."""
    try:
        return int(text)
    except ValueError:
        # int('hello') would raise ValueError - catch it and report cleanly.
        print(f'  could not convert "{text}" to a number')
        return None


if __name__ == "__main__":
    print(running_total([10, 20, 30], debug=True))  # 60, with a trace
    print(to_int('42'))      # 42
    print(to_int('hello'))   # None, with a message

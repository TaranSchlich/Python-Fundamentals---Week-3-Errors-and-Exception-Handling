"""
Week 3 - 01: Preventing Errors
==============================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

The cheapest error to fix is the one you never make. This file collects the
error-prevention practices from the module:

    - IDE tools : most IDEs help prevent errors with three built-in features:
        * syntax highlighting : colors different parts of the code so mistakes
          (like an unclosed string) stand out visually
        * autocompletion      : suggests names as you type, reducing typos
        * linting             : underlines problem code that would error if run
      (These are editor features, so they are described here, not "run".)

    - Incremental development : build a program a little at a time, running it
      often, instead of writing it all at once and debugging a wall of code.
      This applies to professionals too, not just beginners.

    - Readable code : clear names, comments, and consistent formatting make
      bugs easier to spot and prevent in the first place.
"""


# ---------------------------------------------------------------------------
# Readable code: the same logic written two ways
# ---------------------------------------------------------------------------
# Hard to read: cryptic names and no spacing. It works, but a bug could hide here.
def f(a, b):
    return a * b - a * b * 0.1


# Easy to read: descriptive names and a comment explaining the 10% discount.
def discounted_total(price, quantity):
    """Return the price for a quantity of items with a 10% discount."""
    subtotal = price * quantity
    discount = subtotal * 0.10
    return subtotal - discount


# ---------------------------------------------------------------------------
# Incremental development: build a calculation one verified step at a time
# ---------------------------------------------------------------------------
def average_score(scores):
    """Return the average of a list of scores, built up step by step."""
    total = sum(scores)      # step 1: add them up (verify this works first)
    count = len(scores)      # step 2: count them
    return total / count     # step 3: only divide once steps 1 and 2 are correct


if __name__ == "__main__":
    print(discounted_total(2.50, 4))     # 9.0
    print(average_score([90, 80, 100]))  # 90.0

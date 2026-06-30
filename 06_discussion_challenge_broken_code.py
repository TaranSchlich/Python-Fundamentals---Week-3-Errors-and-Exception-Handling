"""
Week 3 Discussion Challenge: Broken Code
========================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Challenge
---------
We were given a block of "mystery" broken code and asked to (1) guess what it is
trying to do and (2) post a corrected version that accomplishes that intent.

The original broken code:

    #mystery code
    n=10
    i=10
    while i>0:
    print i
    if i%2 ==0:
    i = 1/2
    else:
    i=i+1

What it is trying to do (my best guess)
---------------------------------------
The loop starts at i = 10 and prints i while it stays greater than 0. It checks
whether i is even with i % 2 == 0. If i is even it sets i to 1/2 (0.5), and if i
is odd it adds 1. So my read is that it prints the starting number and then keeps
adjusting i based on whether it is even or odd.

The errors in the original
--------------------------
    - Syntax Error : 'print i' is Python 2 syntax; Python 3 needs print(i).
    - Syntax Error : the while loop and the if/else blocks have no indentation.
    - Logical error: with 'while i > 0', once i becomes 0.5 it is never even
      again, so the else branch just keeps adding 1 (0.5, 1.5, 2.5, ...) and the
      loop never ends. A loop that never stops is itself a logical error, so the
      demo below adds a step cap so it terminates.
"""


if __name__ == "__main__":
    # Corrected version, following the original even/odd logic.
    # Fixes: print(i) instead of 'print i', proper indentation, and a step cap
    # so the loop terminates (the literal 'while i > 0' version runs forever
    # once i becomes 0.5).
    i = 10
    steps = 0
    while i > 0 and steps < 10:      # the 'steps < 10' guard keeps this finite
        print(i)
        if i % 2 == 0:               # even number -> set i to 0.5
            i = 1 / 2
        else:                        # odd / non-integer -> add 1
            i = i + 1
        steps += 1

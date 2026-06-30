"""
Week 3 - 03: Interpreting Error Messages
========================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

When Python hits an error it prints a traceback. Reading it is a skill. The
parts to look for:

    - Traceback    : the list of calls that led to the error ("most recent call
      last"), so the bottom is usually closest to the real problem.
    - Code block   : the line of code that triggered the error.
    - Line number  : where the error happened ("line 8"), shown in the traceback.
    - Error type   : the category, e.g. NameError, TypeError, KeyError.
    - Error message: a short explanation, e.g. "name 'greeting' is not defined".

This file deliberately triggers a few common errors and CATCHES them, so the
program keeps running while it prints each error's type and message.
"""


# ---------------------------------------------------------------------------
# Helper: run a function, and if it errors, print the type and message
# ---------------------------------------------------------------------------
def show_error(label, func):
    """Call func and report the error type + message instead of crashing."""
    try:
        func()
    except Exception as error:
        # type(error).__name__ is the Error Type; str(error) is the Error Message.
        print(f'{label}: {type(error).__name__} - {error}')


def cause_name_error():
    # 'greeting' was never defined -> NameError
    print(greeting)  # noqa: F821


def cause_type_error():
    # can't add a string and an integer -> TypeError
    return "age: " + 30


def cause_key_error():
    # 'hours' key does not exist in this dict -> KeyError
    employee = {'rate': 25}
    return employee['hours']


if __name__ == "__main__":
    show_error('Undefined name', cause_name_error)
    show_error('Wrong types', cause_type_error)
    show_error('Missing key', cause_key_error)

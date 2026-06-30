"""
GB885 - Assignment 3: SmartyPants Payroll System
================================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Business case
-------------
SmartyPants is a tutoring service whose tutors are paid an hourly rate. This
program was inherited from a previous analyst and did not run. Working as the
payroll analyst, the goal was to debug the inherited code and deliver a working
system that lets tutors log their shift hours, calculates each tutor's
pay-period salary, and displays every tutor and their salary at once.

This is a script version of the assignment originally completed as a Google
Colab notebook:
https://colab.research.google.com/drive/1kEnLLpRnXSgbrcZKbZSrVUaAJZUM7nOn?usp=sharing

Debugging this code surfaced one of every major error type from Week 3:
    - Syntax Error      : the employee dictionary was missing a brace and a comma
    - Runtime (KeyError): add_hours used a key ('total_hour') that did not exist
    - Indentation Error : salary_calc's return line was not indented
    - Semantic Error    : the display function printed '$salary' as literal text
"""


# ---------------------------------------------------------------------------
# Employee data: a NESTED dictionary
# ---------------------------------------------------------------------------
# Each tutor name is a key; its value is a sub-dictionary with the tutor's
# hourly rate and hours worked. 'hours' starts at 0 and accumulates as shifts
# are logged. (The original code raised Syntax Errors here: a missing '}' after
# Maria's entry and a missing comma after Haruka's.)
employees = {
    'Jan':    {'hourly_rate': 23.50, 'hours': 0},
    'Maria':  {'hourly_rate': 35.25, 'hours': 0},
    'Renee':  {'hourly_rate': 30.50, 'hours': 0},
    'Haruka': {'hourly_rate': 38.00, 'hours': 0},
    'Samir':  {'hourly_rate': 24.75, 'hours': 0},
}


# ---------------------------------------------------------------------------
# add_hours: log a tutor's shift hours (renamed from the inherited 'function1')
# ---------------------------------------------------------------------------
def add_hours(name, shift_hours):
    """Add the hours from one shift to a tutor's running total.

    The inherited version used the key 'total_hour', which does not exist in
    the data structure and raised a KeyError. The correct key is 'hours'.
    """
    new_hours = employees[name]['hours'] + shift_hours
    employees[name]['hours'] = new_hours


# ---------------------------------------------------------------------------
# salary_calc: calculate a tutor's pay (renamed from the inherited 'function2')
# ---------------------------------------------------------------------------
def salary_calc(name):
    """Return a tutor's pay-period salary: hourly rate * total hours worked.

    The inherited version had an Indentation Error (the return line was not
    indented) and used the wrong key ('total_hours' instead of 'hours').
    """
    return employees[name]['hourly_rate'] * employees[name]['hours']


# ---------------------------------------------------------------------------
# display_pay_period_salaries: full report (renamed from inherited 'function3')
# ---------------------------------------------------------------------------
def display_pay_period_salaries():
    """Print each tutor's name and pay-period salary.

    The inherited version ran without an error but printed the word 'salary'
    instead of the value - a Semantic (logical) error. The f-string needed
    '${salary}': a literal '$' followed by the {salary} placeholder.
    """
    for employee in employees:
        salary = salary_calc(employee)
        print(f'{employee} has earned ${salary} this pay period')


if __name__ == "__main__":
    # Log every tutor's shifts for the pay period.
    add_hours('Renee', 8)
    add_hours('Samir', 5)
    add_hours('Maria', 4)
    add_hours('Jan', 10)
    add_hours('Haruka', 4)
    add_hours('Maria', 3)   # Maria's second shift -> her hours accumulate
    add_hours('Haruka', 2)  # Haruka's second shift -> his hours accumulate

    # Spot-check a single tutor, then print the full payroll report.
    print(f"Jan's salary: ${salary_calc('Jan')}")   # 235.0
    print('---')
    display_pay_period_salaries()

# Python Fundamentals — Week 3: Errors and Exception Handling

Week 3 coursework from a Python Fundamentals course, covering **errors and
exception handling**: why errors happen, how to read and interpret them, how to
debug them, and how to prevent them — building toward a graded business-case
activity on payroll for a tutoring service.

Each file is a small, self-contained, runnable program that demonstrates one
concept, documented with comments and clear variable names.

## Repository contents

| File | Topic | What it demonstrates |
|------|-------|----------------------|
| [`01_preventing_errors.py`](01_preventing_errors.py) | Preventing errors | IDE tools, incremental development, readable code |
| [`02_what_is_an_error.py`](02_what_is_an_error.py) | Error types | syntax vs. runtime vs. semantic (logical) errors |
| [`03_interpreting_error_messages.py`](03_interpreting_error_messages.py) | Reading tracebacks | error type, message, and line number in a traceback |
| [`04_debugging_techniques.py`](04_debugging_techniques.py) | Debugging | isolating bugs, print debugging, `try`/`except` |
| [`05_assignment3_payroll.py`](05_assignment3_payroll.py) | **Graded assignment** | SmartyPants payroll system — debugging inherited code (nested dictionaries + reusable functions) |
| [`06_discussion_challenge_broken_code.py`](06_discussion_challenge_broken_code.py) | Discussion challenge | fixing a block of "mystery" broken code |
| [`NOTES.md`](NOTES.md) | Study notes | concept summary for the whole module |

## Featured assignment — SmartyPants Payroll System

The capstone assignment ([`05_assignment3_payroll.py`](05_assignment3_payroll.py))
acts as the payroll analyst for **SmartyPants**, a tutoring service. The program
was inherited from a previous analyst and would not run; the task was to **debug
it** and deliver a working system that:

- lets tutors log their shift hours (`add_hours`),
- calculates each tutor's pay-period salary (`salary_calc`), and
- displays every tutor and their salary at once (`display_pay_period_salaries`).

Debugging the inherited code surfaced one of every major error type from the
module:

| Location | Error type | Fix |
|----------|-----------|-----|
| Employee dictionary | **Syntax Error** | added a missing `}` and a missing comma |
| `add_hours` | **Runtime (KeyError)** | used the correct key `'hours'` (not `'total_hour'`) |
| `salary_calc` | **Indentation Error** | indented the `return` line |
| `display_pay_period_salaries` | **Semantic Error** | used `${salary}` so the value prints, not the word |

Originally built in Google Colab
([notebook link](https://colab.research.google.com/drive/1kEnLLpRnXSgbrcZKbZSrVUaAJZUM7nOn?usp=sharing)).

## Concepts covered

- **Preventing errors** — IDE tools (syntax highlighting, autocompletion, linting), incremental development, readable code
- **Error types** — syntax, runtime (exceptions), and semantic/logical errors
- **Interpreting error messages** — reading a traceback's type, message, and line number
- **Debugging techniques** — isolating bugs, print debugging, `try`/`except`, and the right use of online resources and GenAI

## Running the code

All files use only the Python standard library — no installs required.

```bash
python 01_preventing_errors.py
python 02_what_is_an_error.py
python 03_interpreting_error_messages.py
python 04_debugging_techniques.py
python 05_assignment3_payroll.py
python 06_discussion_challenge_broken_code.py
```

## Learning objectives

By the end of this module I can:
- Understand why errors occur and apply best practices for preventing them
- Interpret error statements and exceptions in Python
- Understand and apply basic debugging techniques
- Understand the role of online resources and generative AI in modern debugging, including when they are and are not appropriate to use

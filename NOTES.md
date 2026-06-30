# Week 3 Study Notes — Errors and Exception Handling

My notes from Module 4 of Python Fundamentals. Week 1 was **control flow** and
Week 2 was **functions and modularity**. This week is about **errors**: why they
happen, how to read them, how to debug them, and how to prevent them.

---

## 1. Preventing Errors

The best way to deal with an error is to avoid it. Most IDEs help with three
built-in features:

| Feature | What it does |
|---------|--------------|
| **Syntax highlighting** | Colors different parts of the code so mistakes stand out. |
| **Autocompletion** | Anticipates what you may want to type next, reducing typos. |
| **Linting** | Underlines problem code that will error if you run it. |

- **Incremental development** — build a program a little at a time, running it
  often. This applies to professionals too, not just beginners.
- **Readable code** — clear names, comments, and consistent formatting prevent
  errors and make the ones that slip through easier to find.

---

## 2. What Is an Error?

Three broad categories:

| Type | When it happens | Does the code run? |
|------|-----------------|--------------------|
| **Syntax Error** | The code breaks Python's grammar rules (missing colon, unbalanced brackets, bad indentation). | No — it won't run at all. |
| **Runtime Error** | Valid syntax, but something fails while running (divide by zero, missing key, undefined name). Also called an *exception*. | It starts, then crashes. |
| **Semantic / Logical Error** | The code runs with no error, but does the wrong thing. | Yes — which is why these are the trickiest. |

> A program that returns no error message hasn't necessarily done what you
> wanted. Always check the output.

---

## 3. Interpreting Error Messages

When Python errors, it prints a **traceback**. The parts to read:

- **Traceback** — the chain of calls that led to the error ("most recent call
  last"), so the bottom line is usually closest to the problem.
- **Code block** — the actual line that triggered the error.
- **Line number** — where it happened (e.g. "line 8").
- **Error type** — the category (`NameError`, `TypeError`, `KeyError`, …).
- **Error message** — a short description (e.g. `name 'greeting' is not defined`).

Common runtime errors:

| Error | Usual cause |
|-------|-------------|
| `NameError` | Using a variable that was never defined. |
| `TypeError` | Mixing incompatible types (e.g. `"age: " + 30`). |
| `KeyError` | Asking a dictionary for a key it doesn't have. |
| `ValueError` | A value of the right type but wrong content (e.g. `int("hello")`). |
| `ZeroDivisionError` | Dividing by zero. |

---

## 4. Debugging Techniques

- **Read the message first** — it names the type, the line, and a short reason.
- **Isolate the problem** — comment out lines and re-run, or start in the middle
  and test up and down one line at a time until you find the line that breaks.
- **Print debugging** — drop in temporary `print()` statements to see what the
  variables actually hold.
- **`try` / `except`** — catch an expected error so the program handles it
  gracefully instead of crashing.

**Online resources & GenAI:** Stack Overflow and AI tools are helpful, but
understand any solution before you use it. Code you copy without understanding
just hides the bug — debugging is a skill to learn, not to outsource.

---

## Learning objectives (from the syllabus)

By the end of this module I can:
- Understand why errors occur and apply best practices for preventing them
- Interpret error statements and exceptions in Python
- Understand and apply basic debugging techniques
- Understand the role of online resources and generative AI in debugging,
  including when they are and are not appropriate to use

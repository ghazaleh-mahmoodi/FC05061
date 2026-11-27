# Session 01 — Hello, Python! 🚀

**FC05061 — Fundamentals of Programming**

This session introduces the basic tools and concepts needed to start programming with Python. We begin by setting up the development environment, writing and running a first Python program, and gradually move toward functions and simple loops.

---

## Topics Covered

### 1. Setting Up the Environment

We learned how to work with the Windows Command Prompt / PowerShell and checked the Python installation using commands such as:

```bash
python -V
python --version
```

We also practiced basic command-line navigation:

```bash
mkdir
cd
dir
```

---

### 2. Writing and Running Python Code

Our first Python program used the `print()` function:

```python
print("Hello, world!")
```

A Python file can be executed from the terminal using:

```bash
python main.py
```

We also used:

```bash
code .
```

to open the current directory in Visual Studio Code.

---

### 3. Working with Visual Studio Code

We introduced the idea of an **IDE (Integrated Development Environment)** and used VS Code for writing and running Python programs.

Some useful shortcuts introduced in class:

- `Ctrl + Alt + Up/Down` — Add multiple cursors
- `Ctrl + H` — Find and Replace
- `^` — Beginning of a line in regular expressions
- `$` — End of a line in regular expressions

---

## 🚀 Rocket Ship Exercise

We built a simple ASCII rocket using Python `print()` statements.

This exercise demonstrates:

- Printing text
- Working with special characters
- Backslashes inside strings
- Raw strings
- Breaking a program into reusable pieces

### Raw Strings

A raw string is created by adding `r` before the opening quotation mark. It tells Python to treat backslashes (`\`) as literal characters instead of interpreting them as escape sequences.

For example:

```python
print("Hello\nWorld")   # Prints on two lines
print(r"Hello\nWorld")  # Prints \n literally
```

Raw strings are useful when working with special characters, file paths, and ASCII art.

The first version constructs the rocket directly using multiple `print()` statements.

The second version organizes different parts of the rocket into functions such as:

```python
def head():
    ...

def body():
    ...

def line():
    ...
```

This provides a first introduction to **functions and code reuse**.

---

## Arithmetic Expressions

We experimented with simple expressions and Python's order of operations.

For example:

```python
2 + 3 * 4
(2 + 3) * 4
```

Python follows the usual arithmetic precedence rules: multiplication and division are evaluated before addition and subtraction, while parentheses can be used to explicitly control the order.

---

## Introduction to `for` Loops

We introduced repetition using `for` and `range()`:

```python
for number in range(start, stop, step):
    print(number)
```

Remember that `stop` is **not included** in the generated sequence.

Examples:

```python
range(1, 11)       # 1, 2, ..., 10
range(2, 11, 2)    # 2, 4, 6, 8, 10
range(1, 11, 2)    # 1, 3, 5, 7, 9
```

We also used loops to practice accumulation and repeated multiplication.

---

## Exercises

### Exercise 1 — Counting

Write three loops that print:

1. Numbers from 1 to 10
2. Even numbers from 1 to 10
3. Odd numbers from 1 to 10

### Exercise 2 — Sum from 1 to n

Complete a function that returns:

```text
1 + 2 + ... + n
```

### Exercise 3 — Factorial

Write a function that calculates:

```text
n! = 1 × 2 × ... × n
```
---

## Session Files

| File | Description |
|---|---|
| `main.py` | Basic output, strings, and arithmetic expressions |
| `rocketship.py` | Building ASCII art with `print()` statements and raw strings |
| `rocketship_functions.py` | Organizing the rocket into functions and using repetition |
| `for_loop.py` | Experiments with variables, `range()`, loops, sums, and multiplication |

---

## Key Takeaways

By the end of this session, you should be able to:

- Run Python programs from the command line
- Use VS Code to edit Python files
- Use `print()` to display output
- Understand basic arithmetic expressions
- Work with strings containing special characters
- Understand and use raw strings
- Define and call simple functions
- Use `for` loops and `range()`
- Use loops to calculate sums and products

---

**FC05061 — Fundamentals of Programming**  
Ghazaleh Mahmoudi
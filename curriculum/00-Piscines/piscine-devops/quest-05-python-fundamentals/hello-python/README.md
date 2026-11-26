## Hello Python

### Welcome to Python (Finally!)

After a week and a half of shell scripting, file permissions, and wrestling with Unix commands, you've earned yourself a change of scenery. Welcome to Python - where syntax errors are friendlier and you don't have to remember whether it's `chmod +x` or `chmod 755` anymore.

### Instructions

Create a file `hello_python.py` and write inside a function `say_hello_python` that returns the string `"Hello Python!"`.

```python
def say_hello_python():
    # this is a function,
    # write your code here
```

### Usage

Here is a possible code to test your function. Put it in another file (ex: `test.py`):

```python
from hello_python import say_hello_python

print(say_hello_python())
```

Run your test file with the following command:

```console
$ python3 test.py
Hello Python!
$
```

> `test.py` file should be in the same directory of `hello_python.py` in order to work.

### A Moment of Relief

Take a breath. No file permissions to debug. No mysterious shell variables to track down. No grep patterns to perfect. Just a simple function that returns a string. This should feel refreshingly straightforward after your recent adventures in the terminal.

### Hints

- Python uses indentation to indicate in which block your code will run (many other languages uses parenthesis instead). It is then very important to indent your code properly.

- `return` is a special world used to say which value a function should return (a function could also not return anything).
  For example `return 10` will return the number ten.

- A string is a set of characters wrapped by `"`.
  For example `"Ciao bella"` is a string containing the worlds `Ciao Bella`.

- In `test.py` we are calling another function named `print`. This function is already present in Python standard library so we don't have to create it. This function at its core is made to write strings in the standard output.

### References

- [Indentation in Python](https://www.w3schools.com/python/gloss_python_indentation.asp)
- [Python print function](https://www.w3schools.com/python/ref_func_print.asp)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1–4. Python 3.10+.

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** Python functions, modules and running a test file.

### Implementation milestones

1. Create `hello_python.py` with `say_hello_python()` returning `Hello Python!`.
2. Import it from `test.py` and run `python3 test.py`.

### Independent test matrix

- [ ] Returns (does not print) the string.

### Original audit and source boundaries

**Note:** The exercise folder is `hello-python`, but the file to submit is `hello_python.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python — Modules](https://docs.python.org/3/tutorial/modules.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/hello-python); original Git blob `1446869a4fc4e639a27ca25346a122a73dc47e0b`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## Candidates checker

### Instructions

Create a file `candidates_checker.py` which will receive the number of candidates as the only argument.
If a wrong number of arguments is passed the script will print `Error: wrong number of arguments` and exit with `1`.

When provided, the argument will always be convertible to `int`, the script will then ask for each candidate the name as string and the age as number.

Once the information for each candidate is retrieved for each of them the script will check the age and print one of the following results:

- `"[name] is not eligible (underaged)"` when the age is less than 18.
- `"[name] is not eligible (over the legal age)"` when the age is more than 60.
- `"[name] is eligible"` when the age is between 18 and 60 (included).

> You must use dictionaries to save the data about the candidates.

### Usage

Here is an example of your script running:

```console
$ python3 candidates_checker.py 3
Add a new candidate:
name: Edoardo
age: 17
Add a new candidate:
name: Michele
age: 60
Add a new candidate:
name: Lea
age: 61
Edoardo is not eligible (underaged)
Michele is eligible
Lea is not eligible (over the legal age)
$
```

Here is an example of bad usage:

```console
$ python3 candidates_checker.py
Error: wrong number of arguments
$
```

### Hints

- In order to succeed your script should print **exactly** the same output as the one in the usage section. So `Add a new candidate:`, `name: ` and `age: ` should be written in the exact same way and order.

- Tough it is not mandatory you could use `if __name__ == '__main__':` to specify the entrypoint of your script.

### References

- [Function strip()](https://docs.python.org/3.11/library/stdtypes.html?highlight=strip#str.strip)
- [String multiplication](https://www.geeksforgeeks.org/create-multiple-copies-of-a-string-in-python-by-using-multiplication-operator/)
- [Entrypoint for a Python script](https://realpython.com/if-name-main-python/)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`custom-calendar`](../custom-calendar/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** `sys.argv`, `input()`, dictionaries and exit codes.

### Implementation milestones

1. Check the argument count; print the error and exit 1 if wrong.
2. Collect name and age per candidate into dicts.
3. Print the eligibility message for each.

### Independent test matrix

- [ ] Ages 17, 18, 60, 61.

### Original audit and source boundaries

**Note:** Submit `candidates_checker.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — sys module](https://docs.python.org/3/library/sys.html)
- [Python — input()](https://docs.python.org/3/library/functions.html#input)
- [Python — Data structures (lists, dicts)](https://docs.python.org/3/tutorial/datastructures.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/candidates-checker); original Git blob `f6cbfff0bf04a69c0e4bce2615f7662f2d153aa6`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

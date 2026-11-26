## concat_string

### Instructions

Create a file `concat_string.py` that contains a function `concat` which takes in two strings as parameters and performs the following operations:

- Concatenates the two strings by adding a comma and space between them.

- Returns the resulting string.

### Usage

Here is an example of how to use the `concat` function in a `test.py` script:

```python
import concat_string
string1 = "Hello"
string2 = "World"
print(concat_string.concat(string1, string2))
```

Below is the expected output:

```console
$ python3 test.py
Hello, World
$
```

### References

[string concatenation](https://docs.python.org/3/tutorial/introduction.html#text)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`hello-python`](../hello-python/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** String concatenation and f-strings.

### Implementation milestones

1. `concat(a, b)` returns `a, b`.

### Independent test matrix

- [ ] Empty strings.

### Original audit and source boundaries

**Note:** Submit `concat_string.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/concat-string); original Git blob `da5f101e64f9524e71fe9e678efcb7090c10cb29`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

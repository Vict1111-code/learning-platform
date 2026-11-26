## Clean the list

### Instructions

Create a file `clean_the_list.py` that contains a function `clean_list` which takes and returns a list of strings and performs the following operations on each list item:

- Removes all spaces before and after (but not between words).

- Capitalizes the first letter (first letter only, other ones should be to lowercase).

- Adds its index number before a separator `x/ `.

- An empty list as input should return an empty list as output.

- And don't forget the milk! (add it at the end of the list if missing).

### Usage

Here is an example of how to use the `clean_list` function:

```python
import clean_the_list
shopping_list = ['tomatoes', 'pastas', 'milk', 'salt']
print(clean_the_list.clean_list(shopping_list))
```

This will output:

```console
$ python test.py
['1/ Tomatoes', '2/ Pastas', '3/ Milk', '4/ Salt']
$
```

### References

[String strip method](https://www.w3schools.com/python/ref_string_strip.asp)
[String capitalize method](https://www.w3schools.com/python/ref_string_capitalize.asp)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`numerical-operations-the-return`](../numerical-operations-the-return/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** List processing: `strip`, `capitalize`, `enumerate`.

### Implementation milestones

1. Strip, capitalise, number items `1/ …`.
2. Add `Milk` if missing; empty list stays empty.

### Independent test matrix

- [ ] Output matches the usage, including the milk rule.

### Original audit and source boundaries

**Note:** Submit `clean_the_list.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python — Data structures (lists, dicts)](https://docs.python.org/3/tutorial/datastructures.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/clean-the-list); original Git blob `a2738000273028c37d40a26f821a9f2b9aad38b8`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

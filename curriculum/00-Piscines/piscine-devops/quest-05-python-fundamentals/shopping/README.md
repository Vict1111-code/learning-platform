## shopping

### Instructions

Create a file `shopping.py` with a function `remember_the_apple(shopping_list)`.

This function input is a list of strings, like this:

```python
['tomatoes', 'pastas', 'apple', 'salt']
```

If the string `'apple'` is not in the list, it should be added. The function return the updated list. If the apple is in the list, simply return it.

If the input list is empty, the returned list should be also empty (don't add the apple in that case).

### Usage

Here is a possible `test.py` to test your function:

```python
import shopping

list_with_apple = ['tomatoes', 'pastas', 'apple', 'salt']
list_without_apple = ['tomatoes', 'pastas', 'salt']

print(shopping.remember_the_apple(list_with_apple))
print(shopping.remember_the_apple(list_without_apple))
```

```bash
$ python test.py
['tomatoes', 'pastas', 'apple', 'salt']
['tomatoes', 'pastas', 'salt', 'apple']
$
```

### Notions

- [Lists](https://docs.python.org/3/tutorial/datastructures.html#)
- [Conditions](https://docs.python.org/3/tutorial/datastructures.html#more-on-conditions)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`merge-two`](../merge-two/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** List membership and mutation.

### Implementation milestones

1. Append `apple` when missing, except for an empty list.

### Independent test matrix

- [ ] Empty list stays empty.

### Original audit and source boundaries

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — Data structures (lists, dicts)](https://docs.python.org/3/tutorial/datastructures.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/shopping); original Git blob `94becd0c8b49a565b5d71288ba87c3362e7d38cf`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

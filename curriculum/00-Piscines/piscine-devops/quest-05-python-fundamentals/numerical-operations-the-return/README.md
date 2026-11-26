## Numerical operations: the return!

### Instructions

Create a file `numerical_operations_the_return.py` containing the following functions:

- `modulo(a, b)`
- `divide(a, b)`
- `integer_division(a, b)`

We assume that `a` and `b` are numbers (`int` or `float`).

> In case of a division by zero or modulo zero your functions should return `0`.

### Usage

Here is a possible `test.py` to test your functions:

```python
import numerical_operations_the_return

print(numerical_operations_the_return.modulo(10, 3))
print(numerical_operations_the_return.divide(10, 3))
print(numerical_operations_the_return.divide(10, 0))
print(numerical_operations_the_return.integer_division(10, 3))
```

```bash
$ python3 test.py
1
3.3333333333333335
0
3
$
```

### Hints

- Some operations will panic in special cases (like division by zero), it is very important to always account for those cases and handle them properly in order to avoid bugs.
- In `Python 2` a division with two integers will return an integer, in `Python 3` it will return a float. We assume you are using `Python 3`, in case you want to force the `Python 3` behavior you can cast one of the operands to float like so: `float(a)`.

### References

- [conditions](https://www.w3schools.com/python/python_conditions.asp)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`numerical-operations`](../numerical-operations/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** `%`, `/`, `//` and guarding division by zero.

### Implementation milestones

1. Implement `modulo`, `divide`, `integer_division`, returning `0` when dividing by zero.

### Independent test matrix

- [ ] Division by zero returns 0.
- [ ] Negative operands follow Python's rules.

### Original audit and source boundaries

**Note:** Submit `numerical_operations_the_return.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — Numeric types and operators](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/numerical-operations-the-return); original Git blob `24e3777150339e8b3298a3efc7dbcfc1f7759fca`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

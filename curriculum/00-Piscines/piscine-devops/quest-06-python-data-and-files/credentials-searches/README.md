## credentials_searches

### Instructions

Create a file `credentials_searches.py` that contains a function `credentials_search` which takes no parameters and searches for the keys `password` and `secret` in a file called `logs.json`.

- If both keys are found, the function should create a new json file named `credentials.json` and save the values of those keys in it.

- If only one of the keys is found, the function should create a new json file named `credentials.json` and save the value of that key in it.

- If neither key is found, the function should not create the `credentials.json` file.

- If the `logs.json` file is empty or is not a json file, the function should not create the `credentials.json` file.

- If the `logs.json` file does not exist, the function should not create the `credentials.json` file.

- If the keys are found in a nested object, the function should create the `credentials.json` file and save the values of the keys in it.

### Usage

Here is an example of how to use the credentials_search function:

With this file `logs.json`:

```json
{
  "password": "test_password",
  "other": "value",
  "secret": "test_secret"
}
```

If you run your function:

```python
credentials_search()
```

Your function should generate this file `credentials.json`:

```json
{
  "password": "test_password",
  "secret": "test_secret"
}
```

### Hints

- The `json` module can be used to read and write JSON files.

- The `os` module can be used to check if a file exists and remove a file.

- Remember that the function should be able to search for the keys `password` and `secret` in nested json objects.

- Using the `isinstance` function could be useful to check if a value is for example a dict.

### References

- [json module](https://www.w3schools.com/python/python_json.asp)

- [os module](https://docs.python.org/3/library/os.html)

- [isinstance function](https://www.w3schools.com/python/ref_func_isinstance.asp)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`write-file`](../write-file/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** Recursive search in nested JSON and defensive file handling.

### Implementation milestones

1. Load `logs.json` safely (missing, empty, invalid).
2. Search nested objects for `password` and `secret` keys.
3. Write `credentials.json` only when at least one is found.

### Independent test matrix

- [ ] Each case in the statement's list.

### Original audit and source boundaries

**Note:** Submit `credentials_searches.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — json module](https://docs.python.org/3/library/json.html)
- [Python — Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/credentials-searches); original Git blob `956a52f03f461cabd9bbb48a3247f5fb70a22f81`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

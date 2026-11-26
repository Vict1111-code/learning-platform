## object_to_json

A lot of information on the web are shared in the JSON format. This exercise will be about transforming object to JSON and vice-versa.

### Instructions

You just landed a new job, congrats! Your new task is to build two functions to allow new users to register to your new shiny website.

The new registration information comes as string formatted as JSON. You need to create a file `object_to_json.py` that will have the following functions inside:

1. `create_new_user` that will receive a `dict` and will return a new object of the class `User` provided below. To be valid, the input `dict` must have a `username` key and an `email` key. The new `User` will have the same `username` and `email` of the input `dict`. If the input `dict` is invalid, the default user will be returned.

```python
class User:
    username = 'user'
    email = 'something@mail.com'
```

2. `user_to_json` that will receive a `User` and will return the object as a string in JSON format. Be aware of the Python types that can be converted to JSON!

### Usage

Here is a possible `test.py` to test your functions:

```python
from object_to_json import create_new_user, user_to_json

registration_0 = '{"username": "mario", "email": "mario@me.it"}'
registration_1 = '{"city": "Rome", "country": "Italy"}'

user_0 = create_new_user(registration_0)
user_1 = create_new_user(registration_1)

print(user_to_json(user_0))
print(user_to_json(user_1))
```

```console
$ python3 test.py
{"username": "mario", "email": "mario@me.it"}
{}
$
```

### Hints

- In python, it is possible to define a class and create a class object with the following syntax:

```python
class MyCalss:                      # define a new class
    attribute1 = 0
    attribute2 = 'something else'

my_obj = MyClass()                  # create an object of MyClass
```

- It is possible to convert an object to `dict` using the `__dict__` casting.

```python
class C:
    a = 1
    b = 2

my_obj = C()
my_obj_dict = my_obj.__dict__ # my_obj_dict will be a dictionary with the object my_obj values
```

### References

- [Class and Object](https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes)
- [json.loads()](https://www.geeksforgeeks.org/json-loads-in-python/)
- [json.dumps()](https://www.geeksforgeeks.org/json-dumps-in-python/)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`string-tokenizer-count`](../string-tokenizer-count/README.md).

## Skills, Tech Stack & Concepts

Python 3.10+. **Focus:** Classes, validation and JSON serialisation.

### Implementation milestones

1. `create_new_user(dict)` returns a `User` when the dict has `username` and `email` keys (see the statement for the invalid case).
2. `user_to_json(user)` serialises the attributes.

### Independent test matrix

- [ ] Missing keys handled as specified.

### Original audit and source boundaries

**Note:** Submit `object_to_json.py`.

The official subject has no public peer-audit file. Test with your own `test.py` as in the usage.

## Learning Resources

- [Python — Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python — json module](https://docs.python.org/3/library/json.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/object-to-json); original Git blob `ca91c278ffdf193514140a30a32c5b2b4df0d349`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## Optional Sum

### Instructions

Write a function named `optionalSum` that accepts two `int` arguments, and an optional `int` argument. Return the sum of all the arguments.

### Optional parameters

In Dart, you can make function arguments optional, meaning that a function can work even if the optional argument is omitted. If the optional parameter is omitted, it is considered to be `null`.

A function with optional parameters:

```dart
void someFunction(int first, int second, [int? third]) {
	if (third != null) {
		print('${first}, ${second}, ${third}');
	} else {
		print('${first}, ${second}');
	}
}

void main() {
	someFunction(1, 2);
	someFunction(1, 2, 3);
}
```

> Optional parameters must come after the required parameters.

> You cannot use both optional and named parameters.

---

## Skills, Tech Stack & Concepts

- **Tech stack:** Dart language, Dart SDK and terminal; Flutter SDK where required by the source.
- **Skills and concepts:** Optional positional parameters and default values.
- **Prerequisites:** Understand the previous foundational Dart concepts and follow the exercise's original input/output contract.
- **Expected learning:** Implement the specified program or function, reason about types and edge cases, and explain the solution against the original audit criteria.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Curated Learning Resources

- [Dart language guide](https://dart.dev/language)
- [Dart functions](https://dart.dev/language/functions)
- [Dart classes](https://dart.dev/language/classes)
- [Dart collections](https://dart.dev/language/collections)

Original task references and audits remain preserved above.

---

**Navigation:** [↑ Quest 1](../README.md) · [Flutter Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## StringReplace

### Instructions

Create a file `StringReplace.java`.

Write a function called `StringReplace` that takes in three parameters: `original_string s`, `target`, and `replacement`. The function should replace all occurrences of target in `original_string s` with `replacement` and return the modified string.

### Expected Functions

```java
public class StringReplace {
    public static String replace(String s, target, replacement) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(StringReplace.replace("javatpoint is a very good website", 'a', 'e'));
        System.out.println(StringReplace.replace("my name is khan my name is java", "is","was"));
        System.out.println(StringReplace.replace("hey i'am java", "I'am","was"));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
jevetpoint is e very good website
my name was khan my name was java
hey i'am java
$
```

### Notions

[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StringContains`](../StringContains/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `String.replace` for `char` and `CharSequence` arguments, and method overloading.

### Implementation milestones

1. Write `replace` so the example compiles: it is called with two `char` targets in one call and two `String` targets in others.
2. Provide overloads (or `Object` parameters converted with `String.valueOf`).
3. Delegate to `String.replace`, which replaces every occurrence and is case-sensitive.

### Independent test matrix

- [ ] `'a'` → `'e'` replaces every `a`.
- [ ] Unmatched case (`I'am` vs `i'am`) leaves the string unchanged.

### Original audit and source boundaries

**Statement inconsistency:** The official expected signature `replace(String s, target, replacement)` omits the parameter types, and the usage passes both `char` and `String`; choose types that make every usage line compile. The original text above is left unchanged.

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StringReplace); original Git blob `4db4001ec465d70bcf57584086894ce208b38347`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

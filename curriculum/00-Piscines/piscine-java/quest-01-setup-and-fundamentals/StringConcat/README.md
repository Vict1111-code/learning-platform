## StringConcat

### Instructions

Create a file `StringConcat.java`.

Write a function `concat` that returns the concatenation of the two strings passed in parameters.

### Expected Functions

```java
public class StringConcat {
    public static String concat(String s1, String s2) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(StringConcat.concat("Hello ", "étudiant !"));
        System.out.println(StringConcat.concat("", "Hello World !"));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
Hello étudiant !
Hello World !
$
```

### Notions

[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StringLength`](../StringLength/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** String concatenation with `+` or `concat`.

### Implementation milestones

1. Return the two strings joined, without adding spaces.

### Independent test matrix

- [ ] Empty first or second string.
- [ ] Non-ASCII text such as `étudiant` is kept unchanged.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StringConcat); original Git blob `bd2f76039ec956f93da7b6b2d1da988ae7a589ad`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

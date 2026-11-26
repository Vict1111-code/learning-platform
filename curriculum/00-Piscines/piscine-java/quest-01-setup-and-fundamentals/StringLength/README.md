## StringLength

### Instructions

Create a file `StringLength.java`.

Write a function `getStringLength` that returns the length of the string passed as parameter.

### Expected Functions

```java
public class StringLength {
    public static int getStringLength(String s) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(StringLength.getStringLength("Hello World !"));
        System.out.println(StringLength.getStringLength(""));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
13
0
$
```

### Notions

[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`HelloWorld`](../HelloWorld/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `String.length()` and method parameters.

### Implementation milestones

1. Return `s.length()`.

### Independent test matrix

- [ ] Empty string returns 0.
- [ ] Accented characters count as one each.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StringLength); original Git blob `c2551be4347231ad4b70cbc30e7e01330d608056`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

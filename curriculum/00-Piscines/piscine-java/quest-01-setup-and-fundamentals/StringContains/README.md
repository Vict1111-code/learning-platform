## StringContains

### Instructions

Create a file `StringContains.java`.

Write a function `isStringContainedIn` that returns true if the string `subString` is contained `s` string.

### Expected Functions

```java
public class StringContains {
    public static boolean isStringContainedIn(String subString, String s) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(StringContains.isStringContainedIn("Hell", "Highway to Hell"));
        System.out.println(StringContains.isStringContainedIn("Hell", "Hello World !"));
        System.out.println(StringContains.isStringContainedIn("Bonjour", "hello World !"));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
true
true
false
$
```

### Notions

[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)  
[Conditional statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/if.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StringConcat`](../StringConcat/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `String.contains` and case sensitivity.

### Implementation milestones

1. Return whether `s` contains `subString` (note the parameter order).

### Independent test matrix

- [ ] `Hell` is found in `Hello World !`.
- [ ] Matching is case-sensitive (`Bonjour` vs `hello`).

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StringContains); original Git blob `8ea45df91d573ca43dc02e20ced3ee53b9412901`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

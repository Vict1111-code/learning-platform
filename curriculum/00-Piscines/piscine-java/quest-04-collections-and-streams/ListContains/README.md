## ListContains

### Instructions

Create a file `ListContains.java`.

Write a function `containsValue` that returns true if the list as parameter contains the element as parameter, false otherwise.

### Expected Functions

```java
import java.util.List;

public class ListContains {
    public static boolean containsValue(List<Integer> list, Integer value) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.util.List;

public class ExerciseRunner {

    public static void main(String[] args) {
        System.out.println(ListContains.containsValue(List.of(9, 13, 8, 23, 1, 0, 89), 8));
        System.out.println(ListContains.containsValue(List.of(9, 13, 8, 23, 1, 0, 89), 10));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
true
false
$
```

### Notions

[List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `List` and `contains`.

### Implementation milestones

1. Return `list.contains(value)`.

### Independent test matrix

- [ ] Empty list; `null` value.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/ListContains); original Git blob `8cacc88f5b112467efa42fcd2288506e293ed194`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

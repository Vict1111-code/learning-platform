## ListEquals

### Instructions

Create a file `ListEquals.java`.

Write a function `areListsEqual` that returns true if the lists in parameters are equal. Returns false otherwise.

### Expected Functions

```java
import java.util.List;

public class ListEquals {
    public static boolean areListsEqual(List<String> list1, List<String> list2) {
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
        System.out.println(ListEquals.areListsEqual(List.of("Alice", "Bob", "Charly", "Emily"), List.of("Alice", "Bob", "Charly", "Emily")));
        System.out.println(ListEquals.areListsEqual(List.of("Alice", "Bob", "Charly", "Emily"), List.of("Alice", "Bob", "Emily", "Charly")));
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

[`ListContains`](../ListContains/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** List equality (order matters).

### Implementation milestones

1. Use `List.equals`, handling `null` lists.

### Independent test matrix

- [ ] Same elements in a different order are not equal.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/ListEquals); original Git blob `39765556edcc4e94e7008643898c50ad3f895b78`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

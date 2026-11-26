## SetEquals

### Instructions

Create a file `SetEquals.java`.

Write a function `areSetsEqual` that returns `true` if the sets as parameters are equal. Returns `false` otherwise.

### Expected Functions

```java
import java.util.Set;

public class SetEquals {
    public static boolean areSetsEqual(Set<String> set1, Set<String> set2) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function:

```java
import java.util.HashSet;
import java.util.Set;
import java.util.TreeSet;

public class ExerciseRunner {

    public static void main(String[] args) {
        Set<String> set1 = new TreeSet<>();
        set1.add("Alice");
        set1.add("Bob");
        set1.add("Charly");

        Set<String> set2 = new TreeSet<>();
        set2.add("Bob");
        set2.add("Charly");
        set2.add("Alice");

        System.out.println(SetEquals.areSetsEqual(set1, set2)); // Expected Output: true

        Set<String> set3 = new HashSet<>();
        set3.add("Alice");
        set3.add("Bob");
        set3.add("Charly");

        Set<String> set4 = new HashSet<>();
        set4.add("Alice");
        set4.add("Bob");
        set4.add("Emily");

        System.out.println(SetEquals.areSetsEqual(set3, set4)); // Expected Output: false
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

[Set](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`SortList`](../SortList/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Set equality ignores order.

### Implementation milestones

1. Use `Set.equals`.

### Independent test matrix

- [ ] Same elements in different insertion orders are equal.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Set](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Set.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/SetEquals); original Git blob `6980aa3b1c05fe7f06f3b626f0d0d37e91ad92e8`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

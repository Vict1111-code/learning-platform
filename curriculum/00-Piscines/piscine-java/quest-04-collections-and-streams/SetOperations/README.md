## SetOperations

### Instructions

Create a file `SetOperations.java`.

Write two functions:

Write a function `union` that takes two sets of integers as parameters and returns a new set that contains all the distinct elements from both sets.

Write a function `intersection` that Takes two sets of integers as parameters and returns a new set that contains the common elements present in both sets.

### Expected Functions

```java
import java.util.HashSet;
import java.util.Set;

public class SetOperations {
    public static Set<Integer> union(Set<Integer> set1, Set<Integer> set2) {
        // your code here
    }

    public static Set<Integer> intersection(Set<Integer> set1, Set<Integer> set2) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your functions:

```java
import java.util.HashSet;
import java.util.Set;

public class ExerciseRunner {

    public static void main(String[] args) {
        Set<Integer> set1 = new HashSet<>();
        set1.add(1);
        set1.add(2);
        set1.add(3);

        Set<Integer> set2 = new HashSet<>();
        set2.add(2);
        set2.add(3);
        set2.add(4);

        Set<Integer> unionSet = SetOperations.union(set1, set2);
        System.out.println(unionSet); // Expected Output: [1, 2, 3, 4]

        Set<Integer> intersectionSet = SetOperations.intersection(set1, set2);
        System.out.println(intersectionSet); // Expected Output: [2, 3]
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
[1, 2, 3, 4]
[2, 3]
$
```

### Notion

[Set](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`SetEquals`](../SetEquals/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Union and intersection with `addAll` and `retainAll` on new sets.

### Implementation milestones

1. Copy into a new `HashSet` before `addAll`/`retainAll` so inputs are unchanged.

### Independent test matrix

- [ ] Disjoint sets give an empty intersection.
- [ ] Inputs are not modified.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Set](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Set.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/SetOperations); original Git blob `2a6ac3a76af824c25fe6e95f88dae212c4da60a0`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## ListSearchIndex

### Instructions

Create a file `ListSearchIndex.java`.

Write a function `findLastIndex` that returns the last index of an element in a list. Returns null otherwise.  
Write a function `findFirstIndex` that returns the first index of an element in a list. Returns null otherwise.  
Write a function `findAllIndexes` that returns a list of all indexes of an element in a list. Returns an empty list otherwise.

### Expected Functions
```java
import java.util.List;

public class ListSearchIndex {
    public static Integer findLastIndex(List<Integer> list, Integer value) {
        // your code here
    }
    public static Integer findFirstIndex(List<Integer> list, Integer value) {
        // your code here
    }
    public static List<Integer> findAllIndexes(List<Integer> list, Integer value) {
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
        System.out.println(ListSearchIndex.findLastIndex(List.of(9, 13, 89, 8, 23, 1, 0, 89), 89));
        System.out.println(ListSearchIndex.findFirstIndex(List.of(9, 13, 89, 8, 23, 1, 0, 89), 89));
        System.out.println(ListSearchIndex.findAllIndexes(List.of(9, 13, 89, 8, 23, 1, 0, 89), 89).toString());
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
7
2
[2, 7]
$ 
```

### Notions
[List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)  
[ArrayList](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/ArrayList.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`ListEquals`](../ListEquals/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `indexOf`, `lastIndexOf` and returning `null` versus an empty list.

### Implementation milestones

1. `findFirstIndex`/`findLastIndex` return `null` when absent.
2. `findAllIndexes` loops and collects indexes.

### Independent test matrix

- [ ] Absent value: `null` and `[]`.
- [ ] Repeated values.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/ListSearchIndex); original Git blob `07d339b0ac88f10246bcc6642728522d5109fd1e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

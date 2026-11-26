## SortList

### Instructions

Create a file `SortList.java`.

Write a function `sort` that returns the ascending sorted list as parameter.     
Write a function `sortReverse` that returns the descending sorted list as parameter.

### Expected Functions

```java
import java.util.List;

public class SortList {

    public static List<Integer> sort(List<Integer> list) {
        // your code here
    }

    public static List<Integer> sortReverse(List<Integer> list) {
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
        System.out.println(SortList.sort(List.of(15, 1, 14, 18, 14, 98, 54, -1, 12)).toString());
        System.out.println(SortList.sortReverse(List.of(15, 1, 14, 18, 14, 98, 54, -1, 12)).toString());
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
[-1, 1, 12, 14, 14, 15, 18, 54, 98]
[98, 54, 18, 15, 14, 14, 12, 1, -1]
$ 
```

### Notions
[List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`ListSearchIndex`](../ListSearchIndex/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Sorting copies with `Collections.sort` or streams and reverse order.

### Implementation milestones

1. Return sorted copies; do not mutate the input unless you choose to and document it.

### Independent test matrix

- [ ] Duplicates and negative numbers.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Collections](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Collections.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/SortList); original Git blob `4ded5712b2324e49840b1be1a71f93c67da528dc`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## KeepTheChange

### Instructions

Create a file `KeepTheChange.java`.

Write a function `computeChange` that returns the list of coins that compose the change.  
As parameters, we have : 
* The amount to decompose into different coins
* The set of existing coins

The awaited solution is the best solution, so must have the minimum number of coins.  
The tests are choosen to have an unique solution.

### Expected Functions

```java
import java.util.List;
import java.util.Set;

public class KeepTheChange {
    public static List<Integer> computeChange(int amount, Set<Integer> coins) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.util.Set;

public class ExerciseRunner {

    public static void main(String[] args) {
        System.out.println(KeepTheChange.computeChange(18, Set.of(1, 3, 7)));
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
[7, 7, 3, 1]
$ 
```

### Notions
[List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)  
[Set](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Set.html)  
[Change computing algorithm](https://tryalgo.org/fr/2016/12/11/rendudemonnaie)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`SortList`](../SortList/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The change-making problem: a minimum-coin solution, not just a greedy one.

### Implementation milestones

1. Try a greedy approach first and find a coin set where it fails.
2. Implement dynamic programming or a search that guarantees the minimum.
3. Return coins in the order shown in the examples.

### Independent test matrix

- [ ] Exact minimum number of coins.
- [ ] Coin sets where greedy is not optimal.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Change-making problem (Wikipedia)](https://en.wikipedia.org/wiki/Change-making_problem)
- [Java 17 API — List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/KeepTheChange); original Git blob `edc2319462efa8bb14829619c13d0d00656ae47f`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

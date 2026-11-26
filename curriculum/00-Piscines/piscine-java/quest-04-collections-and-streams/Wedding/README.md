## Wedding

### Instructions

Create a file `Wedding.java`.

Write a function `createCouple` that returns a map of names which associates randomly a name from the first list to a name of the second list.  
If the lists have different sizes, some names from the bigger list will be ignored.

### Expected Functions

```java
import java.util.Set;
import java.util.Map;

public class Wedding {
    public static Map<String, String> createCouple(Set<String> first, Set<String> second) {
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
        System.out.println(Wedding.createCouple(Set.of("Pikachu", "Dracaufeu", "Tortank"), Set.of("Legolas", "Aragorn", "Gimli")));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
{Pikachu=Legolas, Tortank=Gimli, Dracaufeu=Aragorn}
$
```

### Notions

[Set](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)  
[Map](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`SetOperations`](../SetOperations/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Random pairing and different-sized collections.

### Implementation milestones

1. Shuffle one side, then pair element by element up to the smaller size.

### Independent test matrix

- [ ] Result size equals the smaller set.
- [ ] Every name appears at most once.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Collections](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Collections.html)
- [Java 17 API — Map](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Wedding); original Git blob `142350c0dc4c7455d7dff22391e1fdfacc6691a7`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

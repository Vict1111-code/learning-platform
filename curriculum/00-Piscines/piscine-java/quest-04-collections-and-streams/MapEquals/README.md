## MapEquals

### Instructions

Create a file `MapEquals.java`.

Write a function `areMapsEqual` that returns `true` if the maps as parameters are equal. Returns `false` otherwise.

### Expected Functions

```java
import java.util.Map;

public class MapEquals {
    public static boolean areMapsEqual(Map<String, Integer> map1, Map<String, Integer> map2) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function:

```java
import java.util.Map;

public class ExerciseRunner {
    public static void main(String[] args) {
        Map<String, Integer> map1 = Map.of("Alice", 1, "Bob", 2, "Charly", 3);
        Map<String, Integer> map2 = Map.of("Alice", 1, "Bob", 2, "Charly", 3);
        System.out.println(MapEquals.areMapsEqual(map1, map2)); // Expected Output: true

        Map<String, Integer> map3 = Map.of("Alice", 1, "Bob", 2, "Charly", 3);
        Map<String, Integer> map4 = Map.of("Alice", 1, "Bob", 2, "Emily", 3);
        System.out.println(MapEquals.areMapsEqual(map3, map4)); // Expected Output: false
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

[Map](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`SetEquals`](../SetEquals/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Map equality.

### Implementation milestones

1. Use `Map.equals`.

### Independent test matrix

- [ ] Same keys with one different value are not equal.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Map](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/MapEquals); original Git blob `1e759fb2cbb1f187193716d92a6232d46b8678f9`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

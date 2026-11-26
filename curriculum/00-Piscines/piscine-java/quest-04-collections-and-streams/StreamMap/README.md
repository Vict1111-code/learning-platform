## StreamMap

### Instructions

Create a file `StreamMap.java`.

Create a function `sumOfStringLength` which returns the sum of the length of the strings in the stream.  
Create a function `upperCaseAllString` which returns the list of all the strings in upper case.  
Create a function `uniqIntValuesGreaterThan42` which keeps only doubles greater than 42, transforms the doubles to integers and returns them as a set.


### Expected Functions
```java
public class StreamMap {
    public static Integer sumOfStringLength(Stream<String> s) {
        // your code here
    }

    public static List<String> upperCaseAllString(Stream<String> s) {
        // your code here
    }
    
    public static Set<Integer> uniqIntValuesGreaterThan42(Stream<Double> s) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.io.IOException;
import java.util.stream.Stream;

public class ExerciseRunner {
    public static void main(String[] args) throws IOException {
        System.out.println(StreamMap.sumOfStringLength(Stream.of("Bonjour", "le", "monde !")));
        System.out.println(StreamMap.upperCaseAllString(Stream.of("IL", "Fait", "beaU !!")));
        System.out.println(StreamMap.uniqIntValuesGreaterThan42(Stream.of(23.439, 42.34, 39194.4)));
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
16
[IL, FAIT, BEAU !!]
[42, 39194]
$ 
```

### Notions
[Stream](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/stream/Stream.html)  


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 4 collection exercises.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Stream `map`, `filter`, `mapToInt` and collecting to `List`/`Set`.

### Implementation milestones

1. `sumOfStringLength`: map to lengths and sum.
2. `upperCaseAllString`: map and collect to a list.
3. `uniqIntValuesGreaterThan42`: filter > 42, convert to int, collect to a set.

### Independent test matrix

- [ ] Empty streams.
- [ ] Duplicates collapse in the set.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Stream](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/stream/Stream.html)
- [Java 17 API — Collectors](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/stream/Collectors.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StreamMap); original Git blob `2eab6d2de25c2f1dfbef5c88afa6b41844b82c37`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

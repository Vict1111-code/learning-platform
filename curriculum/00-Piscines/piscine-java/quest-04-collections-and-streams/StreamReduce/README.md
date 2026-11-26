## StreamReduce

### Instructions

Create a file `StreamReduce.java`.

Create a function `sumAll` which returns the sum of integers in the stream.  
Create a function `divideAndAddElements` which sums the result of the division, of all the integers in the stream, by the divider.  


### Expected Functions
```java
public class StreamReduce {
    public static Integer sumAll(Stream<Integer> s) {
        // your code here
    }

    public static Integer divideAndAddElements(Stream<Integer> s, int divider) {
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
        System.out.println(StreamReduce.sumAll(Stream.of(3, 5, 7, 10)));
        System.out.println(StreamReduce.sumAll(Stream.of()));
        System.out.println(StreamReduce.divideAndAddElements(Stream.of(3, 5, 7, 10), 2));
        System.out.println(StreamReduce.divideAndAddElements(Stream.of(), 2));
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
25
0
11
0
$ 
```

### Notions
[Stream](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/stream/Stream.html)  
[Reduce](https://www.baeldung.com/java-stream-reduce)  


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StreamMap`](../StreamMap/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `reduce` and integer division inside streams.

### Implementation milestones

1. `sumAll` with `reduce(0, Integer::sum)`.
2. `divideAndAddElements`: divide each element first, then sum.

### Independent test matrix

- [ ] Integer division truncates per element.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Stream](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/stream/Stream.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StreamReduce); original Git blob `26390e94858141b81a7d4d387c609c86507a6dc1`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

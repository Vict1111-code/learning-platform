## ComputeArray

### Instructions

Create a file `ComputeArray.java`.

Write a function `computeArray` that receives an integer array, and returns a new array with computed values.

- If the item is a multiple of 3, it is multiplied by 5
- If the item is a multiple of 3 + 1 (e.g. 1, 4, 7, ...), it is incremented by 7
- If the item is a multiple of 3 + 2 (e.g. 2, 5, 8, ...), it stays unchanged.

### Expected Functions

```java
public class ComputeArray {
    public static int[] computeArray(int[] array) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        int[] array = ComputeArray.computeArray(new int[]{9, 13, 8, 23, 1, 0, 89});
        for (int i : array) {
            System.out.print(i + " ");
        }
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
45 20 8 23 8 0 89
$
```

### Notions

[Array](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/arrays.html)  
[Conditional statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/if.html)  
[Loop statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/for.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`IsEven`](../IsEven/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Arrays, loops, the modulo operator, and returning a new array.

### Implementation milestones

1. Create a result array of the same length.
2. Apply the three rules by `item % 3`.
3. Return the new array without modifying the input.

### Independent test matrix

- [ ] The statement's example array.
- [ ] Zero and negative numbers: in Java `-1 % 3` is `-1`, so check how negatives map to the three rules.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Arrays](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Arrays.html)
- [Java Tutorial — Operators](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/operators.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/ComputeArray); original Git blob `7be653832e12e0ca0f4a380e188e6060343c1146`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

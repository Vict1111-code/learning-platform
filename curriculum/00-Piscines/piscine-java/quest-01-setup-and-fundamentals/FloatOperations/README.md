## FloatOperations

### Instructions

Create a file `FloatOperations.java`.

Write the following functions:

- Write a function `divideTwoFloats` that returns the float division of two floats passed as parameter.
- Write a function `addTwoFloats` that returns the sum of two floats passed as parameter.

### Expected Functions

```java
public class FloatOperations {
    public static float addTwoFloats(float a, float b) {
        // your code here
    }
    public static float divideTwoFloats(float a, float b) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println("Add");
        System.out.println(FloatOperations.addTwoFloats(1.0f, 2.5f));
        System.out.println(FloatOperations.addTwoFloats(15.18f, 68.28347f));

        System.out.println("Divide");
        System.out.println(FloatOperations.divideTwoFloats(7.0f, 2.0f));
        System.out.println(FloatOperations.divideTwoFloats(5.6f, 6.9f));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
Add
3.5
83.46347
Divide
3.5
0.8115942
$
```

### Notions

[Primitive Links](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html)  
[Operations](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/op1.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`IntOperations`](../IntOperations/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `float` arithmetic and floating-point precision.

### Implementation milestones

1. Implement `addTwoFloats` and `divideTwoFloats` with `float` parameters and return types.

### Independent test matrix

- [ ] Results print like the statement (e.g. `83.46347`, `0.8115942`).
- [ ] Do not switch to `double`; it changes the printed digits.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Primitive data types](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/FloatOperations); original Git blob `24b3ef968cc6605b466d65a0271b8c586434278c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

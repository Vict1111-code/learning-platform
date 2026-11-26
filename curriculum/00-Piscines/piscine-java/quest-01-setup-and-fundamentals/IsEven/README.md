## IsEven

### Instructions

Create a file `IsEven.java`.

Write a function `isEven` that returns true if the int passed in parameter is even, otherwise returns false.

### Expected Functions

```java
public class IsEven {
    public static boolean isEven(int a) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        System.out.println(IsEven.isEven(2));
        System.out.println(IsEven.isEven(26));
        System.out.println(IsEven.isEven(57));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
true
true
false
$
```

### Notions

[Primitive Links](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html)  
[Logic operations](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/op2.html)  
[Operations](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/op1.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`IntOperations`](../IntOperations/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The modulo operator and boolean return values.

### Implementation milestones

1. Return `a % 2 == 0`.

### Independent test matrix

- [ ] Even, odd, zero and negative numbers.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Operators](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/operators.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/IsEven); original Git blob `4a5d6bb4773afdff233f3ff4ca51c45ddd13d01d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

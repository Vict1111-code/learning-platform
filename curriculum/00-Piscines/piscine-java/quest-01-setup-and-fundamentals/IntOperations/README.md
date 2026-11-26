## IntOperations

### Instructions

Create a file `IntOperations.java`.

Write the following functions:

- `addTwoIntegers` that returns the sum of two integers passed as parameter.
- `substractTwoIntegers` that subtracts the second parameter from the first parameter, and returns the result.
- `multiplyTwoIntegers` that returns the multiplication of two integers passed as parameter.
- `divideTwoIntegers` that returns the Euclidian division of two integers passed as parameter. We ignore the divide by 0 case.

### Expected Functions

```java
public class IntOperations {
    public static int addTwoIntegers(int a, int b) {
        // your code here
    }
    public static int subtractTwoIntegers(int a, int b) {
        // your code here
    }
    public static int multiplyTwoIntegers(int a, int b) {
        // your code here
    }
    public static int divideTwoIntegers(int a, int b) {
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
        System.out.println(IntOperations.addTwoIntegers(1, 2));
        System.out.println(IntOperations.addTwoIntegers(15, 68));

        System.out.println("Subtract");
        System.out.println(IntOperations.subtractTwoIntegers(4, 1));
        System.out.println(IntOperations.subtractTwoIntegers(10, 23));

        System.out.println("Multiply");
        System.out.println(IntOperations.multiplyTwoIntegers(3, 6));
        System.out.println(IntOperations.multiplyTwoIntegers(12, 11));

        System.out.println("Divide");
        System.out.println(IntOperations.divideTwoIntegers(8, 2));
        System.out.println(IntOperations.divideTwoIntegers(13, 4));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
Add
3
83
Subtract
3
-13
Multiply
18
132
Divide
4
3
$
```

### Notions

[Primitive Links](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html)  
[Operations](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/op1.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1 string exercises.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Integer arithmetic and integer (truncating) division.

### Implementation milestones

1. Implement add, subtract, multiply and divide as `static int` methods.
2. Use the method names from the **Expected Functions** block.

### Independent test matrix

- [ ] `divideTwoIntegers` truncates (e.g. 13 / 3 = 4).
- [ ] Negative results are handled.

### Original audit and source boundaries

**Statement inconsistency:** The instructions spell `substractTwoIntegers`, but the expected code and usage use `subtractTwoIntegers`; follow the code. The original text above is left unchanged.

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Operators](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/operators.html)
- [Java Tutorial — Primitive data types](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/IntOperations); original Git blob `b42bb75932169e0ce14aba30884943fac267484e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## DoOp

### Instructions

Create a file named `DoOp.java`.

Write a function `operate` that returns the result of the given arithmetic operation specified in the parameters. The arguments should be passed in the following order:
- The first argument is the left operand
- The second argument is the operation sign
- The third argument is the right operand


### Expected Functions

```java
public class DoOp {
    public static String operate(String[] args) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(DoOp.operate(new String[]{"1","+","2"}));
        System.out.println(DoOp.operate(new String[]{"1","-","1"}));
        System.out.println(DoOp.operate(new String[]{"1","%","0"}));
        System.out.println(DoOp.operate(args));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
3
0
Error
it depend on the input.
$
```

### Notions

[Command-Line Arguments](https://docs.oracle.com/javase/tutorial/essential/environment/cmdLineArgs.html)
[Operators](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/operators.html)
[Conditional statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/if.html)
[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)
[Array](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/arrays.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`IntOperations`](../IntOperations/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Command-line style `String[]` arguments, `Integer.parseInt`, a switch on the operator, and error output.

### Implementation milestones

1. Parse the left and right operands.
2. Support the operators used in the examples (`+`, `-`, `*`, `/`, `%`).
3. Return `Error` for division or modulo by zero and when the argument count is wrong.

### Independent test matrix

- [ ] `1 + 2` → `3`, `1 - 1` → `0`, `1 % 0` → `Error`.
- [ ] Running with no arguments does not crash.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Command-line arguments](https://docs.oracle.com/javase/tutorial/essential/environment/cmdLineArgs.html)
- [Java Tutorial — Operators](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/operators.html)
- [Java Tutorial — The switch statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/switch.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/DoOp); original Git blob `40b57111bbe2adadda82e3ee771046c8f1616e64`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

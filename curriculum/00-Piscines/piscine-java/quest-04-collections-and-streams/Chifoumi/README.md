## Chifoumi

### Prerequisite

Create a file `ChifoumiAction.java` and paste the following code inside it:

```java
public enum ChifoumiAction {
    ROCK, PAPER, SCISSOR
}
```

### Instructions

Create a file `Chifoumi.java`.

Write a function `getActionBeatenBy` which takes an action as a parameter, and returns the action which is beaten by the argument.

The actions:

- `ROCK` will return `SCISSOR`
- `PAPER` will return `ROCK`
- `SCISSOR` will return `PAPER`

Use the `switch` operator.

### Expected Functions

```java
public class Chifoumi {
    public static ChifoumiAction getActionBeatenBy(ChifoumiAction chifoumiAction) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(Chifoumi.getActionBeatenBy(ChifoumiAction.ROCK));
        System.out.println(Chifoumi.getActionBeatenBy(ChifoumiAction.PAPER));
        System.out.println(Chifoumi.getActionBeatenBy(ChifoumiAction.SCISSOR));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
SCISSOR
ROCK
PAPER
$
```

### Notions

[Switch statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/switch.html)  
[Enum](https://docs.oracle.com/javase/tutorial/java/javaOO/enum.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1 and Quest 2.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Enums and the `switch` statement.

### Implementation milestones

1. Create `ChifoumiAction` exactly as given.
2. Return the beaten action with a `switch`.

### Independent test matrix

- [ ] All three actions map correctly.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Enum types](https://docs.oracle.com/javase/tutorial/java/javaOO/enum.html)
- [Java Tutorial — The switch statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/switch.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Chifoumi); original Git blob `8679a9a2e2aa67919893c624a9eaa39a9bfce95f`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

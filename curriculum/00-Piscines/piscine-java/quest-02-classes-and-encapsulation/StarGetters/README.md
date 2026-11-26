## StarGetters

### Instructions

Now, we will update the accessibility of the properties.

In order to still have access to them, we need to implement getters and setters for each property :

- `getX` and `setX` for the `x` property
- `getY` and `setY` for the `y` property
- `getZ` and `setZ` for the `z` property
- `getName` and `setName` for the `name` property

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        CelestialObject defaultStar = new CelestialObject();
        System.out.println(defaultStar.getX());
        System.out.println(defaultStar.getY());
        System.out.println(defaultStar.getZ());
        System.out.println(defaultStar.getName());

        defaultStar.setName("Terre");
        defaultStar.setX(0.43);
        defaultStar.setY(0.98);
        defaultStar.setZ(1.43);
        System.out.println(defaultStar.getX());
        System.out.println(defaultStar.getY());
        System.out.println(defaultStar.getZ());
        System.out.println(defaultStar.getName());
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
0.0
0.0
0.0
Soleil
0.43
0.98
1.43
Terre
$
```

### Notions

[Method](https://docs.oracle.com/javase/tutorial/java/javaOO/methods.html)  
[Property](https://docs.oracle.com/javase/tutorial/java/javaOO/variables.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarProperties`](../StarProperties/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Encapsulation: private fields with getters and setters.

### Implementation milestones

1. Make the fields private.
2. Add `getX`/`setX`, `getY`/`setY`, `getZ`/`setZ`, `getName`/`setName`.

### Independent test matrix

- [ ] Fields are no longer accessible directly.
- [ ] Each setter changes the value its getter returns.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Controlling access](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarGetters); original Git blob `ac328381613e6064a71d6e35845c2d6e88cf734d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

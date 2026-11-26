## StarInheritance

### Instructions

Create a new class `Star` in a file named `Star.java`.

This class inherits from `CelestialObject`. We add a private double property `magnitude`, with public getter and setter.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Star star = new Star();
        
        System.out.println(star.getName());
        System.out.println(star.getX());
        System.out.println(star.getY());
        System.out.println(star.getZ());
        System.out.println(star.getMagnitude());
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Soleil
0.0
0.0
0.0
0.0
$ 
```

### Notions

[Subclasses](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarStatic`](../StarStatic/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Subclassing with `extends` and adding a private field.

### Implementation milestones

1. Create `Star extends CelestialObject` with private `magnitude` and its getter/setter.

### Independent test matrix

- [ ] A `Star` can use the inherited methods.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarInheritance); original Git blob `09f289f0904882a8a06df5001d093b4246d3636c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## Singleton

### Instructions

In this quest, we will implement some design patterns.

At first, we will implement the singleton pattern.

```mermaid
classDiagram
class Excalibur{
    -String name
    -Excalibur INSTANCE$
    -Excalibur(String name)
    +getName() String
    +getInstance()$ Excalibur
}
Excalibur <-- Excalibur
```

Here is the matching class diagram. Create the matching class in the matching file.

When calling `getInstance` method, an instance of Excalibur with name "Sword" should be returned.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args)  {
        System.out.println(Excalibur.getInstance().getName());
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Sword
$
```

### Notions
[Class diagram](https://fr.wikipedia.org/wiki/Diagramme_de_classes)  



---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quests 2–3.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The Singleton pattern; reading Mermaid class diagrams.

### Implementation milestones

1. Private constructor, private static `INSTANCE`.
2. `getInstance` returns the same `Excalibur` named `Sword` every time.

### Independent test matrix

- [ ] Two calls return the same object.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Refactoring.Guru — Singleton](https://refactoring.guru/design-patterns/singleton)
- [Mermaid — Class diagrams](https://mermaid.js.org/syntax/classDiagram.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Singleton); original Git blob `3d21f34ccc30e4948eab8c9f94b7073050ca25f9`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

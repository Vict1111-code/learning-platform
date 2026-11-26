## AdventureInterface

### Instructions

We will now use a new principle : interfaces.

Let's create an interface `Tank` in a file `Tank.java`.
It has one method : `getShield` that returns an integer.

Create another interface `Healer` in a file `Healer.java`. It has two methods : 
* `heal` which takes a `Character` as parameter and returns nothing.
* `getHealCapacity` which returns an integer.

### Notions
[Interface](https://docs.oracle.com/javase/tutorial/java/IandI/createinterface.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`AdventureMonster`](../AdventureMonster/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Declaring interfaces.

### Implementation milestones

1. `Tank` with `int getShield()`.
2. `Healer` with `void heal(Character)` and `int getHealCapacity()`.

### Independent test matrix

- [ ] Both interfaces compile on their own files.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Interfaces](https://docs.oracle.com/javase/tutorial/java/IandI/createinterface.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/AdventureInterface); original Git blob `465ab1659a440fb4a6563e8999d6b8d7615b4e02`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

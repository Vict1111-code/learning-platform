## AdventureMonster

### Instructions

Create a new class `Monster` in a new file `Monster.java`.

This class inherits from `Character`.

It has one constructor, with the same parameters as `Character` (`name` and `maxHealth`).

You need to override `toString` method, use the following format : 
* if the monster is still alive : `<name> is a monster with <currentHealth> HP`.
* Otherwise : `<name> is a monster and is dead`.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Character aragorn = new Character("Aragorn", 20);
        Monster slime = new Monster("Slime", 15);

        System.out.println(Character.printStatus());

        Character winner = Character.fight(aragorn, slime);

        System.out.println(Character.printStatus());
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
------------------------------------------
Characters currently fighting : 
 - Aragorn : 20/20
 - Slime is a monster with 15 HP
------------------------------------------
------------------------------------------
Characters currently fighting : 
 - Aragorn : 11/20
 - Slime is a monster and is dead
------------------------------------------
$ 
```

### Notions
[Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`AdventureUtils`](../AdventureUtils/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Subclass constructors and overriding `toString` by state.

### Implementation milestones

1. `Monster extends Character` with a `(name, maxHealth)` constructor.
2. `toString`: alive vs dead format.

### Independent test matrix

- [ ] A monster is also listed by `printStatus`.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)
- [Java Tutorial — Overriding methods](https://docs.oracle.com/javase/tutorial/java/IandI/override.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/AdventureMonster); original Git blob `66e1db7d875e7e56d0a08b2ca1c52d244cf83a6a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

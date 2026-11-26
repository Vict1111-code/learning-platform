## AdventureCatch

### Instructions

Now, we will throw and catch some exceptions.

For the methods `attack`, `takeDamage` and `heal`, if the character is already dead, you must throw a `DeadCharacterException`. Do this for all the `Character` subclasses.  

The `fight` method should not throw an exception, so you will need to catch the exception in this method.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Weapon excalibur = new Weapon("Excalibur", 7);
        Weapon baton = new Weapon("Baton", 3);
        Templar arthur = new Templar("Arthur", 30, 5, 3, excalibur);
        Sorcerer merlin = new Sorcerer("Merlin", 28, 2, baton);

        try {
            arthur.takeDamage(50);
        } catch (DeadCharacterException e) {
            System.out.println(e.getMessage());
        }

        try {
            arthur.takeDamage(2);
        } catch (DeadCharacterException e) {
            System.out.println(e.getMessage());
        }
        try {
            arthur.attack(merlin);
        } catch (DeadCharacterException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
The templar Arthur is dead.
The templar Arthur is dead.
$ 
```

### Notions
[Try](https://docs.oracle.com/javase/tutorial/essential/exceptions/try.html)  
[Catch](https://docs.oracle.com/javase/tutorial/essential/exceptions/catch.html)  
[Declaring thrown](https://docs.oracle.com/javase/tutorial/essential/exceptions/declaring.html)  
[Throwing](https://docs.oracle.com/javase/tutorial/essential/exceptions/throwing.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`AdventureException`](../AdventureException/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Throwing and catching checked exceptions and `throws` clauses.

### Implementation milestones

1. Throw `DeadCharacterException` from `attack`, `takeDamage` and `heal` when the character is already dead.
2. Add `throws` declarations where needed.
3. Catch inside `fight` so it never throws.

### Independent test matrix

- [ ] Attacking a dead character throws; `fight` still returns a winner.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Exceptions](https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/AdventureCatch); original Git blob `5cbb870cf238643a2ccc44fddc70642864d35c24`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

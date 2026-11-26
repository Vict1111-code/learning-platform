## AdventurException

### Instructions

Create a new class `DeadCharacterException` in a new file `DeadCharacterException.java`.  
This class is an exception so should inherit from `Exception`.

This class has a constructor which takes a `Character` as parameter.

It has one method `getMessage` which returns a String : `The <sorcerer | monster | templar> <character.name> is dead.`.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Weapon feu = new Weapon("Boule de feu", 7);
        Sorcerer triss = new Sorcerer("Triss Merigold", 30, 5, feu); 
        Templar geralt = new Templar("Geralt de Riv", 28, 2, 5, feu); 
        DeadCharacterException exceptionTriss = new DeadCharacterException(triss);
        DeadCharacterException exceptionGeralt = new DeadCharacterException(geralt);
        
        System.out.println(exceptionTriss.getMessage());
        System.out.println(exceptionGeralt.getMessage());
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
The sorcerer Triss Merigold is dead.
The templar Geralt de Riv is dead.
$ 
```

### Notions
[Exception](https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`AdventureWeapon`](../AdventureWeapon/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Custom checked exceptions.

### Implementation milestones

1. `DeadCharacterException extends Exception` with a `Character` constructor.
2. `getMessage` → `The <sorcerer|monster|templar> <name> is dead.`

### Independent test matrix

- [ ] The type word is lower-case and matches the subclass.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Exceptions](https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/AdventureException); original Git blob `f91920d5387903b607bcc6fdd2b2c58704ded37f`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

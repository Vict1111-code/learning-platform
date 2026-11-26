## AdventureSorcerer

### Instructions

We will now implement our first interface through a new class : `Sorcerer` in a file named `Sorcerer.java`.

This class implements the `Healer` interface and inherits from `Character`. It has a new attribute : an integer `healCapacity`.

It has a constructor with three parameters : 
* `name`,
* `maxHealth`
* `healCapacity`

From the `Healer` interface : 
* `getHealCapacity` returns the property `healCapacity`
* `heal` adds `healCapacity` to the currentHealth of the `Character` in parameter. Beware that `currentHealth` can't be greater the `maxHealth`. You may need to change the accessibility of the `currentHealth` attribute in `Character` class to be able to update the value.

You will override `toString` method with the following format : `<name> is a sorcerer with <currentHealth> HP. It can heal <healCapacity> HP.`
If its `currentHeal` is equal to 0, the format is `<name> is a dead sorcerer. So bad, it could heal <healCapacity> HP.`

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Sorcerer gandalf = new Sorcerer("Gandalf", 20, 5);
        Character frodon = new Character("Frodon", 20);
        Sorcerer saroumane = new Sorcerer("saroumane", 10, 3);

        Character.fight(frodon, saroumane);
        
        gandalf.heal(frodon);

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
 - Gandalf is a sorcerer with 20 HP. It can heal 5 HP.
 - Frodon : 16/20
 - Saroumane is a dead sorcerer. So bad, it could heal 3 HP.
------------------------------------------
$ 
```

### Notions
[Implementation](https://docs.oracle.com/javase/tutorial/java/IandI/usinginterface.html)  
[Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`AdventureInterface`](../AdventureInterface/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Extending a class and implementing an interface; changing visibility so subclasses can update health.

### Implementation milestones

1. `Sorcerer extends Character implements Healer` with `healCapacity`.
2. `heal` caps the target's health at `maxHealth` (you may need a protected setter).
3. `toString` alive and dead formats.

### Independent test matrix

- [ ] Healing never exceeds max health.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Interfaces](https://docs.oracle.com/javase/tutorial/java/IandI/createinterface.html)
- [Java Tutorial — Controlling access](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/AdventureSorcerer); original Git blob `8592b0eb9db96c032e085416b05e440aa5042cde`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

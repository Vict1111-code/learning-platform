## AdventureWeapon

### Instructions

We create now the weapon for our adventurers. Create a new class `Weapon` in a new file `Weapon.java`.

It has two attributes : 
* A String called `name` with a getter.
* An integer called `damage` with a getter.

The constructor takes in both attributes as parameters.

Let's override `toString` method for this class : it returns a string under the format `<name> deals <damage> damages`

Now, add a weapon attribute to the `Character` class, in its constructor and in the constructor of all subclasses.

In all subclasses, in `attack` method, you need to use `damage` when calling `takeDamage` method. If the character has no weapon, use the previous defined damage per subclasses.
 
Update `toString` method of all subclasses by using the concatenation of the current value with the following string : `He has the weapon <weapon.toString>`.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Weapon narsil = new Weapon("Narsil", 15);
        Weapon baguette = new Weapon("Baguette magique", 20);
        Weapon massue = new Weapon("Massue", 8);
        Monster troll = new Monster("Troll", 30,  massue);
        Sorcerer dumbledore = new Sorcerer("Dumbledore", 25, 5, baguette);
        Templar alistair = new Templar("Alistair", 18, 2, 3, narsil);

        Character.fight(alistair, troll);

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
 - Troll is a monster and is dead. He has the weapon Massue deals 8 damages.
 - Dumbledore is a sorcerer with 25 HP. It can heal 5 HP. He has the weapon Baguette magique deals 20 damages.
 - Alistair is a strong Templar with 12 HP. It can heal 2 HP and has a shield of 3. He has the weapon Narsil deals 15 damages.
------------------------------------------
$ 
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`AdventureAbstract`](../AdventureAbstract/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Composition: characters hold an optional `Weapon`.

### Implementation milestones

1. `Weapon(name, damage)` with getters and `toString`.
2. Add a weapon to every constructor.
3. Use the weapon's damage when present, else the previous default.
4. Append `He has the weapon <weapon>` to each `toString`.

### Independent test matrix

- [ ] Characters without a weapon still behave as before.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Classes and objects](https://docs.oracle.com/javase/tutorial/java/javaOO/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/AdventureWeapon); original Git blob `4d0f9bb482c25f28939e6f2b6535113c02b050cf`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

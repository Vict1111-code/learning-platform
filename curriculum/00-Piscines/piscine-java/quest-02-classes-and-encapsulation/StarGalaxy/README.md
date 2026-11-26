## StarGalaxy

### Instructions

Create a new class `Galaxy` in a file named `Galaxy.java`.

It has one private property : `celestialObjects` of type `List<CelestialObject>`.

It has one constructor with no parameters, which initialises `celestialObjects` property with an empty list.

We add a getter for `celestialObjects` property (`getCelestialObjects`).

We create a new method `addCelestialObject` with a `CelestialObject` argument. This method adds the object in parameter to the `celestialObjects` list.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.util.List;

public class ExerciseRunner {

    public static void main(String[] args) {
        Galaxy galaxy = new Galaxy();
        CelestialObject lune = new CelestialObject("Lune", -123.12, 392.238, 32.31);
        Star betelgeuse = new Star("Betelgeuse", 128.23, -12.82, 32.328, 1289.3);
        Planet naboo = new Planet("Naboo", 17.4389, 8349.1, 8943.92, betelgeuse);
        
        galaxy.addCelestialObject(lune);
        galaxy.addCelestialObject(betelgeuse);
        galaxy.addCelestialObject(naboo);
        
        List<CelestialObject> celestialObjects = galaxy.getCelestialObjects();
        
        for (CelestialObject celestialObject : celestialObjects) {
            System.out.println(celestialObject.toString());
        }
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Lune is positioned at (-123,120, 392,238, 32,310)
Betelgeuse shines at the 1289.300 magnitude
Naboo circles around Betelgeuse at the 12220.902 AU
$ 
```

### Notions

[Polymorphism](https://docs.oracle.com/javase/tutorial/java/IandI/polymorphism.html)



---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarPlanet`](../StarPlanet/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** A class holding a `List` of a base type (polymorphism).

### Implementation milestones

1. `Galaxy` with private `List<CelestialObject>` initialised empty.
2. `getCelestialObjects` and `addCelestialObject`.

### Independent test matrix

- [ ] Stars, planets and plain objects can all be added.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html)
- [Java Tutorial — Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarGalaxy); original Git blob `60e14c8b11ab59e825fc424e49c36d704f61084f`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## StarPlanet

### Instructions

Create a new class `Planet` in a file named `Planet.java`.

This class inherits `CelestialObject`.  
It has one private property : `centerStar` of type `Star`.

There are two constructors :

- One with no parameters, which calls the superclass constructor with no parameters. In this case, the `centerStar` property is initialised with the default Star constructor.
- The other with many parameters :
  - `name`
  - `x`
  - `y`
  - `z`
  - `centerStar`
    which calls the superclass constructor with full parameters.

We add a getter and a setter for the centerStar property (`getCenterStar` and `setCenterStar`).

We override the `hashCode` and `equals`, using the `centerStar` property.

Finally, we override `toString` method. The returned String must have the following format : `<name> circles around <centerStar.name> at the <distanceWithCenterStar> AU`.
The `distanceWithCenterStar` is computed with the help of `distanceBetween` method taking as parameter the planet and its center star.##

# Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Planet earth = new Planet();
        Planet naboo = new Planet("Naboo", 17.4389, 8349.1, 8943.92, new Star("Betelgeuse", 128.23, -12.82, 32.328, 1289.3));

        System.out.println(naboo.toString());
        System.out.println(earth.toString());
        System.out.println(naboo.getCenterStar().toString());
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
Naboo circles around Betelgeuse at the 12220.902 AU
Soleil circles around Soleil at the 0.000 AU
Betelgeuse shines at the 1289.300 magnitude
$
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarOverride`](../StarOverride/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Composition (a `Planet` has a `Star`), default objects, and reusing static helpers.

### Implementation milestones

1. Create `Planet extends CelestialObject` with private `centerStar`.
2. Default constructor uses a default `Star`; full constructor takes `(name, x, y, z, centerStar)`.
3. Override `equals`/`hashCode` with `centerStar`; `toString` uses the distance to the centre star.

### Independent test matrix

- [ ] `toString` matches the statement's format for both constructors.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)
- [Java 17 API — Object (equals, hashCode, toString)](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Object.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarPlanet); original Git blob `16b731144d940f446d461491277d106eb80e9d77`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

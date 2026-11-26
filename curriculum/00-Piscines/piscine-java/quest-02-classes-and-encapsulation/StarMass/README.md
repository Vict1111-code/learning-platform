## StarMass

### Instructions

For this last exercise, let's compute the mass of all objects in a galaxy, according to their type.

Firstly, let's add a mass property (it will be an integer) to all objects. I let you guess the class where to add it ;)
You need to add the getter and setter for this property too. You will need to add a mass argument to all the constructors.

In the `Galaxy` class, we will add a new method `computeMassRepartition` which returns a Map. This map will have as keys the Strings `Star`, `Planet` or `Other`. The values will be the sum of the mass of the objects by their type.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Galaxy galaxy = new Galaxy();
        CelestialObject charron = new CelestialObject("Charron", -123.12, 392.238, 32.31, 157);
        CelestialObject lune = new CelestialObject("Lune", 3928.32, 327.239, -12.92, 3987);
        Star betelgeuse = new Star("Betelgeuse", 128.23, -12.82, 32.328, 1289.3, 538595);
        Star altair = new Star("Betelgeuse", 43894.34, -324.43, 9438.23, 123.54, 137273);
        Star bellatrix = new Star("Bellatrix", 584.34, 2103.32, -102.43, 413.2, 5483724);
        Planet naboo = new Planet("Naboo", 17.4389, 8349.1, 8943.92, betelgeuse, 32454);
        Planet tatooine = new Planet("Tatooine", 17.4389, 8349.1, 8943.92, betelgeuse, 2345);
        Planet mercure = new Planet("Mercure", 17.4389, 8349.1, 8943.92, altair, 19438);
        Planet venus = new Planet("Venus", 17.4389, 8349.1, 8943.92, altair, 9283);
        Planet mars = new Planet("Mars", 17.4389, 8349.1, 8943.92, altair, 2183);
        
        galaxy.addCelestialObject(lune);
        galaxy.addCelestialObject(charron);
        galaxy.addCelestialObject(mars);
        galaxy.addCelestialObject(mercure);
        galaxy.addCelestialObject(tatooine);
        galaxy.addCelestialObject(altair);
        galaxy.addCelestialObject(venus);
        galaxy.addCelestialObject(betelgeuse);
        galaxy.addCelestialObject(naboo);
        galaxy.addCelestialObject(bellatrix);
        
        System.out.println(galaxy.computeMassRepartition().toString());
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
{Star=6159592, Planet=65703, Other=4144}
$ 
```

### Notions

[InstanceOf](https://www.baeldung.com/java-instanceof)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarGalaxy`](../StarGalaxy/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Adding a field across a hierarchy, `instanceof`, and building a `Map` summary.

### Implementation milestones

1. Add an integer `mass` with getter/setter in the base class and a mass argument to every constructor.
2. `computeMassRepartition` returns a map with keys `Star`, `Planet` and `Other`.
3. Check `Planet`/`Star` before falling back to `Other`.

### Independent test matrix

- [ ] The statement example prints `{Star=6159592, Planet=65703, Other=4144}`.
- [ ] Stars and planets are not counted under `Other`.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Map](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html)
- [Java Tutorial — Inheritance](https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarMass); original Git blob `b26aaea68c300a665a2da4ff1169f6667a521f7e`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

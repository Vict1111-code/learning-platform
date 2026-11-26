## StarStatic

### Instructions

Let's add some computation.

Our objective is to compute the distance between celestial objects. As you may have guessed, the values x, y and z are the coordinates of the object. Their unit is AU (Astronomical Unit) which is 150 000 000 km.

We will add two `static` and `public` methods :

- `getDistanceBetween` which takes two CelestialObject as parameters and returns a double corresponding to the distance between the two objects.
- `getDistanceBetweenInKm` which takes two CelestialObject as parameters and returns a double corresponding to the distance in km between the two objects.

We add a public constant double property, named `KM_IN_ONE_AU` with the value of 150 000 000.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        CelestialObject defaultStar = new CelestialObject();
        CelestialObject earth = new CelestialObject("Terre", 1.0, 2.0, 2.0);

        System.out.println(CelestialObject.getDistanceBetween(defaultStar, earth));
        System.out.println(CelestialObject.getDistanceBetweenInKm(defaultStar, earth));
        System.out.println(CelestialObject.KM_IN_ONE_AU);
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
3.0
4.5E8
1.5E8
$
```

### Notions

[Class Member / Static](https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html)  
[Math](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Math.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarUtils`](../StarUtils/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `static` methods and constants, and 3D Euclidean distance.

### Implementation milestones

1. Add `public static final double KM_IN_ONE_AU = 150_000_000`.
2. `getDistanceBetween` uses `Math.sqrt` of squared differences.
3. `getDistanceBetweenInKm` multiplies by the constant.

### Independent test matrix

- [ ] Distance between an object and itself is 0.
- [ ] Distance is symmetric.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Class members (static)](https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html)
- [Java 17 API — Math](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Math.html)
- [Euclidean distance (Wikipedia)](https://en.wikipedia.org/wiki/Euclidean_distance)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarStatic); original Git blob `0ce32f09ff86b72e0a675fc30c604631209bf48d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

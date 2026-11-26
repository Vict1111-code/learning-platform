## StarUtils

### Instructions

Now, let's add some useful methods to our class.

First, `toString` method which returns a literal version of our class. The format is the following : `<name> is positioned at (<x>, <y>, <z>)`. The printed double will have a precision of 3 decimals.

Then, `equals(Object object)` method which will return true if all properties of the object in parameter are equal to the current object.

As we have overriden `equals` method, we need to override `hashCode` method. This method returns an integer. If two objects are equal (using the `equals` method), then the results of their hashCode method should be equal.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        CelestialObject celestialObject = new CelestialObject();
        CelestialObject earth = new CelestialObject("Terre", 1.0, 2.0, 2.0);
        CelestialObject earth1 = new CelestialObject("Terre", 1.0, 2.0, 2.0);

        System.out.println(earth.toString());
        System.out.println(earth.equals(earth1));
        System.out.println(earth.equals(celestialObject));

        System.out.println(earth.hashCode());
        System.out.println(celestialObject.hashCode());
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
Terre is positioned at (1.000, 2.000, 2.000)
true
false
2129490293
-1811995559
$
```

### Notions

[Equals](<https://docs.oracle.com/javase/10/docs/api/java/lang/Object.html#equals(java.lang.Object)>)  
[HashCode](<https://docs.oracle.com/javase/10/docs/api/java/lang/Object.html#hashCode()>)  
[ToString](<https://docs.oracle.com/javase/10/docs/api/java/lang/Object.html#toString()>)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarConstructors`](../StarConstructors/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Overriding `toString`, `equals` and `hashCode` consistently.

### Implementation milestones

1. `toString` → `<name> is positioned at (<x>, <y>, <z>)` with the statement's number formatting.
2. `equals(Object)` compares all four fields and handles `null` and other types.
3. `hashCode` with `Objects.hash` so equal objects share a hash.

### Independent test matrix

- [ ] Equal objects have equal hash codes.
- [ ] `equals(null)` returns false.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Object (equals, hashCode, toString)](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Object.html)
- [Java 17 API — Objects](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Objects.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarUtils); original Git blob `523895a9eae4eb3f3a4ff48aa681c87d2948e7cf`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

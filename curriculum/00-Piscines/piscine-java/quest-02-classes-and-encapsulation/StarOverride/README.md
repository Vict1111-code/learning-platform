## StarOverride

### Instructions

In the `Star` class, let's add a new constructor with the following arguments : 
* the `name`
* the position `x`
* the position `y`
* the position `z`
* the `magnitude`  
It calls the constructor of the superclass `CelestialObject`.

We will override `hashCode` and `equals` methods, using `magnitude` property.

Finally, we override `toString` method. The returned String must have the following format : `<name> shines at the <magnitude> magnitude`

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Star star = new Star();
        Star star2 = new Star();
        Star proxima = new Star("Proxima", 18.389, 832.32, 218, 0.4);
        
        System.out.println(star.toString());
        System.out.println(proxima.toString());
        System.out.println(star.equals(star2));
        System.out.println(star.equals(proxima));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Soleil shines at the 0.000 magnitude
Proxima shines at the 0.400 magnitude
true
false
$ 
```

### Notions

[Override](https://docs.oracle.com/javase/tutorial/java/IandI/override.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarInheritance`](../StarInheritance/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Calling `super(...)` and overriding `equals`, `hashCode` and `toString` in a subclass.

### Implementation milestones

1. Add the five-argument constructor calling the superclass constructor.
2. Include `magnitude` in `equals` and `hashCode`.
3. `toString` → `<name> shines at the <magnitude> magnitude`.

### Independent test matrix

- [ ] Two stars differing only in magnitude are not equal.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Overriding methods](https://docs.oracle.com/javase/tutorial/java/IandI/override.html)
- [Java 17 API — Object (equals, hashCode, toString)](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Object.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarOverride); original Git blob `696cc4af5f2f973160000ad3c017b9969ab87d0a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

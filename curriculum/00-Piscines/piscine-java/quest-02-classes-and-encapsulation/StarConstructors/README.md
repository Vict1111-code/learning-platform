## StarConstructors

### Instructions

We will now add two constructors :

* The default one, with no parameters which initialises the properties with following values :
    * `x` : `0.0`
    * `y` : `0.0`
    * `z` : `0.0`
    * `name` : `"Soleil"`
* The second one takes four parameters and sets the values of `name`, `x`, `y` and `z`.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        CelestialObject defaultStar = new CelestialObject();
        System.out.println(defaultStar.x);
        System.out.println(defaultStar.y);
        System.out.println(defaultStar.z);
        System.out.println(defaultStar.name);

        CelestialObject earth = new CelestialObject("Terre", 0.43, 0.98, 1.43);
        System.out.println(earth.x);
        System.out.println(earth.y);
        System.out.println(earth.z);
        System.out.println(earth.name);
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
0.0
0.0
0.0
Soleil
0.43
0.98
1.43
Terre
$ 
```

### Notions

[Class](https://docs.oracle.com/javase/tutorial/java/javaOO/classdecl.html)  
[Property](https://docs.oracle.com/javase/tutorial/java/javaOO/variables.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StarGetters`](../StarGetters/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Default and parameterised constructors, constructor chaining with `this(...)`.

### Implementation milestones

1. Default constructor: `0.0, 0.0, 0.0, "Soleil"`.
2. Second constructor: `(name, x, y, z)`.

### Independent test matrix

- [ ] Both constructors set every field.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Constructors](https://docs.oracle.com/javase/tutorial/java/javaOO/constructors.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarConstructors); original Git blob `b589d86925ac9f7c5fe598e1bdb2ae80ff5a66d6`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

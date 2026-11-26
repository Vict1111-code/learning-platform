## StarProperties

### Instructions

In the following quest, we will work with the same files and classes. You should keep them from one exercise to the following.

Create a file `CelestialObject.java`.

Create a public class named `CelestialObject`.  
The class must contain four properties : 
* x (double)
* y (double)
* z (double)
* name (String)

The (x, y, z) properties are the coordinates of the object.

For the moment, you should declare the properties as public.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        CelestialObject celestialObject = new CelestialObject();
        System.out.println(celestialObject.x);
        System.out.println(celestialObject.y);
        System.out.println(celestialObject.z);
        System.out.println(celestialObject.name);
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
null
$ 
```

### Notions
[Class](https://docs.oracle.com/javase/tutorial/java/javaOO/classdecl.html)  
[Property](https://docs.oracle.com/javase/tutorial/java/javaOO/variables.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Declaring a class with public fields; files are reused and extended through the whole Star series.

### Implementation milestones

1. Create `CelestialObject.java` with public `x`, `y`, `z` (double) and `name` (String).

### Independent test matrix

- [ ] The runner can read and write each field directly.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Classes and objects](https://docs.oracle.com/javase/tutorial/java/javaOO/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/StarProperties); original Git blob `294a1f467cf133f53d03914abc8242f6a3b1d162`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 2](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## Factory

### Instructions

Now let's implement the Factory Design Pattern

```mermaid
classDiagram
class Driver {
    <<abstract>>
    +createTransport()* Transport
}
class CarDriver {
  +createTransport() Transport
}
class PlaneDriver {
  +createTransport() Transport
}

class Transport {
    <<interface>>
    +getDistance()* int
}
class Car {
  +getDistance() int
}
class Plane {
  +getDistance() int
}

class DriverFactory {
  + getDriver(Type: String) Driver
  
}

class TransportFactory {
  + getTransport(Type: String) int
}

Driver <|-- CarDriver
Driver <|-- PlaneDriver
Transport <|-- Car
Transport <|-- Plane
```

Here is the matching class diagram. Create the matching classes in the matching files.

The method createTransport of CarDriver should build and return a Car using TransportFactory, and for the PlaneDriver class, it should build and return a Plane.

The car should return 600 and the plane should return 10000.

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args)  {

        System.out.println(DriverFactory.getDriver("Car").createTransport().getDistance());
        System.out.println(DriverFactory.getDriver("Plane").createTransport().getDistance());
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
600
10000
$
```

### Notions
[Class diagram](https://fr.wikipedia.org/wiki/Diagramme_de_classes)  



---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`Singleton`](../Singleton/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The Factory Method pattern.

### Implementation milestones

1. Abstract `Driver.createTransport()`; `CarDriver`/`PlaneDriver` return `Car`/`Plane`.
2. Implement `Transport.getDistance`.

### Independent test matrix

- [ ] Each driver creates the right transport.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Refactoring.Guru — Factory Method](https://refactoring.guru/design-patterns/factory-method)
- [Mermaid — Class diagrams](https://mermaid.js.org/syntax/classDiagram.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Factory); original Git blob `98218959cd3c37cb67ccf78bd376ed34ae8532ec`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## Builder

### Instructions

Now let's implement the Builder Design Pattern

```mermaid
classDiagram
class Housing {
    <<interface>>
    +setSize(int size)*
    +setPrice(int price)*
    +setRooms(int rooms)*
    +setName(String name)*
}
class House {
    +setSize(int size)
    +setPrice(int price)
    +setRooms(int rooms)
    +setName(String name)
    +toString() String
}
class Apartment {
    +setSize(int size)
    +setPrice(int price)
    +setRooms(int rooms)
    +setName(String name)
    +toString() String
}
class HousingBuilder {
    <<interface>>
    +setSize(int size)* HousingBuilder
    +setPrice(int price)* HousingBuilder
    +setRooms(int rooms)* HousingBuilder
    +setName(String name)* HousingBuilder
    +build()* Housing
}

class HouseBuilder {
    -House house
    +setSize(int size) HousingBuilder
    +setPrice(int price) HousingBuilder
    +setRooms(int rooms) HousingBuilder
    +setName(String name) HousingBuilder
    +build() Housing
}
class ApartmentBuilder {
    -Apartment apartment
    +setSize(int size) HousingBuilder
    +setPrice(int price) HousingBuilder
    +setRooms(int rooms) HousingBuilder
    +setName(String name) HousingBuilder
    +build() Housing
}

Housing <|.. Apartment
Housing <|.. House
HousingBuilder <|.. ApartmentBuilder
HousingBuilder <|.. HouseBuilder

```

Here is the matching class diagram. Create the matching classes in the matching files.

The `Apartment` and `House` class should have an empty constructor.

The `toString` method of `Apartment` should return : `Apartment{size=<size>, price=<price>, rooms=<rooms>, name='<name>'}`  
The `toString` method of `House` should return : `House{size=<size>, price=<price>, rooms=<rooms>, name='<name>'}`

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args) {
        Housing house = new HouseBuilder()
                .setName("Maison")
                .setRooms(4)
                .setSize(80)
                .setPrice(100000)
                .build();
        Housing apartment = new ApartmentBuilder()
                .setName("Appart")
                .setRooms(2)
                .setSize(30)
                .setPrice(25000)
                .build();

        System.out.println(house);
        System.out.println(apartment);
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
House{size=80, price=100000, rooms=4, name='Maison'}
Apartment{size=30, price=25000, rooms=2, name='Appart'}
$
```

### Notions
[Class diagram](https://fr.wikipedia.org/wiki/Diagramme_de_classes)  



---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`Factory`](../Factory/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The Builder pattern.

### Implementation milestones

1. Implement `Housing` in `House` and `Apartment` (empty constructors) as in the diagram.
2. Write `HouseBuilder` and `ApartmentBuilder` whose setters return the builder and whose `build()` returns the object.
3. Implement the exact `toString` formats.

### Independent test matrix

- [ ] The usage prints `House{size=80, price=100000, rooms=4, name='Maison'}` and the apartment equivalent.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Refactoring.Guru — Builder](https://refactoring.guru/design-patterns/builder)
- [Mermaid — Class diagrams](https://mermaid.js.org/syntax/classDiagram.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Builder); original Git blob `3afe4cc7d763391662918116d66caaf83cd12d1d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

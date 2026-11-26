## Decorator

### Instructions

Now let's implement the Decorator Design Pattern

```mermaid
classDiagram
class Raclette {
    <<interface>>
    +getCalories()* int
    +getIngredients()* String 
}
class BaseRaclette {
    +getCalories() int
    +getIngredients() String
}
class RacletteDecorator {
    <<abstract>>
    -Raclette raclette
    +RacletteDecorator(Raclette raclette)
    +getCalories() int
    +getIngredients() String
}
class WithPickles {
    -Raclette raclette
    +RacletteDecorator(Raclette raclette)
    +getCalories() int
    +getIngredients() String
}
class WithColdMeats {
    -Raclette decoratedRaclette
    +RacletteDecorator(Raclette raclette)
    +getCalories() int
    +getIngredients() String
}

Raclette <|.. BaseRaclette
Raclette <|.. RacletteDecorator
RacletteDecorator <|-- WithPickles
RacletteDecorator <|-- WithColdMeats


```

Here is the matching class diagram. Create the matching classes in the matching files.

Here is the description : 
* `BaseRaclette` :
  * `getCalories` should return 1000
  * `getIngredients` should return "Patate, fromage à raclette"
* `RacletteDecorator` :
  * `getCalories` should return the `getCalories` of the `decoratedRaclette` attribute
  * `getIngredients` should return the `getIngredients` of the `decoratedRaclette` attribute
* `WithPickles` :
  * `getCalories` should return the addition of 50 and the `getCalories` of the `decoratedRaclette` attribute
  * `getIngredients` should return the concatenation of `getIngredients` of the `decoratedRaclette` attribute and ", cornichons"
* `WithColdMeats` :
  * `getCalories` should return the addition of 350 and the `getCalories` of the `decoratedRaclette` attribute
  * `getIngredients` should return the concatenation of `getIngredients` of the `decoratedRaclette` attribute and ", charcuterie"

For each class, implement the `toString` method to return "`getIngredients()` pour `getCalories()` calories".

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

    public static void main(String[] args)  {
        Raclette r = new BaseRaclette();
        System.out.println(r);
        r = new WithPickles(r);
        System.out.println(r);
        r = new WithColdMeats(r);
        System.out.println(r);
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Patate, fromage à raclette pour 1000 calories
Patate, fromage à raclette, cornichons pour 1050 calories
Patate, fromage à raclette, cornichons, charcuterie pour 1400 calories
$
```

### Notions
[Class diagram](https://fr.wikipedia.org/wiki/Diagramme_de_classes)  



---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`Builder`](../Builder/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The Decorator pattern.

### Implementation milestones

1. `BaseRaclette` implements `Raclette`.
2. Abstract `RacletteDecorator` wraps a `Raclette`.
3. `WithColdMeats` and `WithPickles` add calories and ingredients.

### Independent test matrix

- [ ] Decorators stack in any order.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Refactoring.Guru — Decorator](https://refactoring.guru/design-patterns/decorator)
- [Mermaid — Class diagrams](https://mermaid.js.org/syntax/classDiagram.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Decorator); original Git blob `87fc754330b02d86c0437f9007734359e4c6e556`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

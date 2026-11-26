## Strategy

### Instructions

Now let's implement the Visitor Design Pattern

```mermaid
classDiagram
class Context {   
    -OperationStrategy operationStrategy
    +Context()
    +changeStrategy(OperationStrategy operationStrategy)
    +execute(int a, int b) int
}

class OperationStrategy {
    +execute(int a, int b)* int
}

class AddStrategy {
    +execute(int a, int b) int
}

class ConcatStrategy {
    +execute(int a, int b) int
}

class MaxStrategy {
    +execute(int a, int b) int
}

Context o-- OperationStrategy
OperationStrategy <|.. AddStrategy
OperationStrategy <|.. ConcatStrategy
OperationStrategy <|.. MaxStrategy
```

Here is the matching class diagram. Create the matching classes in the matching files.

Here is the description : 
* For `Context` :
  * `operationStrategy` field should be initialized with a `AddStrategy`
  * `changeStrategy` should update the `operationStrategy` field
  * `execute` should return the result of `operationStrategy.execute`
* For `AddStrategy` :
  * `execute` should return the sum of the two integers (e.g. a = 2, b = 4, then should return 6)
* For `ConcatStrategy` :
  * `execute` should return the concatenation of the two integers (e.g. a = 2, b = 4, then should return 24)
* For `MaxStrategy` :
  * `execute` should return the max of the two integers (e.g. a = 2, b = 4, then should return 4)

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {

  public static void main(String[] args)  {
    Context context = new Context();
    System.out.println(context.execute(23, 43));

    context.changeStrategy(new MaxStrategy());
    System.out.println(context.execute(23, 43));

    context.changeStrategy(new ConcatStrategy());
    System.out.println(context.execute(23, 43));
  }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
66
43
2343
$
```

### Notions
[Class diagram](https://fr.wikipedia.org/wiki/Diagramme_de_classes)  



---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`Observer`](../Observer/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** The Strategy pattern.

### Implementation milestones

1. `Context` holds an `OperationStrategy` and can change it.
2. Implement add, concat and max strategies.

### Independent test matrix

- [ ] Switching strategy changes `execute` results.

### Original audit and source boundaries

**Statement inconsistency:** The statement's first line says "Visitor Design Pattern", but the diagram and names describe the Strategy pattern. The original text above is left unchanged.

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Refactoring.Guru — Strategy](https://refactoring.guru/design-patterns/strategy)
- [Mermaid — Class diagrams](https://mermaid.js.org/syntax/classDiagram.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Strategy); original Git blob `e7e84cff3dc51a472b3fe57a45319dd76e694308`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 6](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## FormatDate

### Instructions

Create a file `FormatDate.java`.

Write a function `formatToFullText` that returns a formatted string using the date as parameter. The awaited format is `Le 22 août de l'an 2021 à 13h25m et 46s`    
Write a function `formatSimple` that returns a formatted string using the date as parameter. The awaited format is `febbraio 13 22`  
Write a function `formatIso` that returns a formatted string using the time as parameter. The awaited format is `16:18:56.8495847`

### Expected Functions

```java
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;

public class FormatDate {

    public static String formatToFullText(LocalDateTime dateTime) {
        // your code here
    }

    public static String formatSimple(LocalDate date) {
        // your code here
    }

    public static String formatIso(LocalTime time) {
        // your code here
    }

}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;

public class ExerciseRunner {

    public static void main(String[] args) {
        System.out.println(FormatDate.formatToFullText(LocalDateTime.of(2021, 8, 22, 13, 25, 46)));
        System.out.println(FormatDate.formatSimple(LocalDate.of(2022, 2, 13)));
        System.out.println(FormatDate.formatIso(LocalTime.of(16, 18, 56, 8495847)));
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Le 22 août de l'an 2021 à 13h25m et 46s
febbraio 13 22
16:18:56.008495847
$ 
```

### Notions
[LocalDate](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/time/LocalDate.html)  
[LocalTime](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/time/LocalTime.html)  
[LocalDateTime](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/time/LocalDateTime.html)  
[DateTimeFormatter](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/time/format/DateTimeFormatter.html)  
[Locale](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Locale.html)

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`ParseDate`](../ParseDate/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Formatting dates in different locales and patterns.

### Implementation milestones

1. French full-text format.
2. Italian `MMMM dd yy`-style format.
3. ISO time format.

### Independent test matrix

- [ ] Output equals the statement's examples exactly, including accents.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — DateTimeFormatter](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/FormatDate); original Git blob `be1a599a8298ee22c6b065d4c6c7f227e123aa55`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

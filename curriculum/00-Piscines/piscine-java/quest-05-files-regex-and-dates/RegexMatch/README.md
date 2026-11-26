## RegexMatch

### Instructions

Create a file `RegexMatch.java`.

Write a function `containsOnlyAlpha` that returns `true` if the string as parameter contains only alpha characters.  
Write a function `startWithLetterAndEndWithNumber` that returns `true` if the string as parameter starts with one letter and ends with one number.  
Write a function `containsAtLeast3SuccessiveA` that returns `true` if the string as parameter contains at least 3 successive A.

### Expected Functions
```java
public class RegexMatch {
    public static boolean containsOnlyAlpha(String s) {
        // your code here
    }
    
    public static boolean startWithLetterAndEndWithNumber(String s) {
        // your code here
    }
    
    public static boolean containsAtLeast3SuccessiveA(String s) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function
:

```java
import java.io.IOException;

public class ExerciseRunner {

    public static void main(String[] args) throws IOException {
        System.out.println(RegexMatch.containsOnlyAlpha("azejkdfhjsdf"));
        System.out.println(RegexMatch.containsOnlyAlpha("azejkd fhjsdf"));
        System.out.println(RegexMatch.startWithLetterAndEndWithNumber("asjd jd34jds jkfd6f5"));
        System.out.println(RegexMatch.startWithLetterAndEndWithNumber("asjd jd34jds jkfd6."));
        System.out.println(RegexMatch.containsAtLeast3SuccessiveA("sdjkAAAAAsdjksj"));
        System.out.println(RegexMatch.containsAtLeast3SuccessiveA("sdjkAAsdaaasdjksj"));
    }
}
```
          
and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
true
false
true
false
true
false
$ 
```

### Notions
[Pattern](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/regex/Pattern.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1 string exercises.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Regular expressions with `matches` and `find`.

### Implementation milestones

1. Write one pattern per method and test against the examples.

### Independent test matrix

- [ ] Empty strings.
- [ ] `AAA` within a longer string.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Pattern](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/regex/Pattern.html)
- [Java Tutorial — Regular expressions](https://docs.oracle.com/javase/tutorial/essential/regex/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/RegexMatch); original Git blob `38274c37f15a5d8ceb62d9cbe7a35d03768534e3`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

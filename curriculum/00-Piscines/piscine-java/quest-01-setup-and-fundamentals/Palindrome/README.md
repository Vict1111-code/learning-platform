## Palindrome

### Instructions

Create a file `Palindrome.java`.

Write a function `isPalindrome` that returns true if the String in parameter is a palindrome, i.e. Have same spelling backwards and forwards (e.g. 'kayak').

### Expected Functions

```java
public class Palindrome {
    public static boolean isPalindrome(String s) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(Palindrome.isPalindrome("ressasser"));
        System.out.println(Palindrome.isPalindrome("Bonjour"));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
true
false
$
```

### Notions

[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)  
[Conditional statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/if.html)  
[Loop statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/for.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StringLength`](../StringLength/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Comparing characters from both ends, or `StringBuilder.reverse`.

### Implementation milestones

1. Compare `s` with its reverse, or walk two indexes towards the middle.

### Independent test matrix

- [ ] `ressasser` → true, `Bonjour` → false.
- [ ] Empty and one-letter strings.
- [ ] Decide and test how case is handled.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Palindrome); original Git blob `d9356b33b69dfad41246d4d6c11b5becba2b1c1d`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

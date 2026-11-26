## CleanExtract

### Instructions

Create a file `CleanExtract.java`.

You are given a single string consisting of several substrings; each separated by a `|` character. Unfortunately, some of these substrings contain unnecessary characters that need to be removed in order to form a well-structured output string.

For each substring, you need to extract the portion of the substring which is between the first and last `.`. The leading and trailing white spaces must be removed. The strings should then be joined together, using a space to separate each substring.

Write a function `CleanExtract` to solve this problem.

### Expected Functions

```java
public class CleanExtract {
    public static String extract(String s) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
public class ExerciseRunner {
    public static void main(String[] args) {
        System.out.println(CleanExtract.extract("The|. quick brown. | what do you ..| .fox .|. Jumps over the lazy dog. ."));
        System.out.println(CleanExtract.extract("  | Who am .I  | .love coding,  |  |.  Coding is fun . | ...  "));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
The quick brown fox Jumps over the lazy dog.
I love coding, Coding is fun .
$
```

### Notions

[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)
[Array](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/arrays.html)
[Conditional statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/if.html)
[Loop statement](https://docs.oracle.com/javase/tutorial/java/nutsandbolts/for.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`StringReplace`](../StringReplace/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** `split` on `|` (a regex metacharacter), `indexOf`/`lastIndexOf`, `trim`, and joining pieces.

### Implementation milestones

1. Split with `\\|`.
2. For each piece keep the text between the first and last `.`, then trim.
3. Join the non-empty results with single spaces.

### Independent test matrix

- [ ] Both statement examples match exactly.
- [ ] Pieces with one dot, no dot and only spaces.

### Original audit and source boundaries

**Statement inconsistency:** The text rule alone does not explain every example output (pieces with a single dot or no dot); use both examples to pin down those cases. The original text above is left unchanged.

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)
- [Java 17 API — Pattern](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/regex/Pattern.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/CleanExtract); original Git blob `6bab19860b7da3164d9a84f74b9e3c4b27fc14ef`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

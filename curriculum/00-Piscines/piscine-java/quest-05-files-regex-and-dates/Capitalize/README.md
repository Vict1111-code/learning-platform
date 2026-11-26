## Capitalize

### Instructions

Create a file named `Capitalize.java`.

Write a function `capitalize` that reads the text from a file given as the first parameter and writes the result to a file given as the second parameter.

### Provided files

You can find the [input](input.txt) and its [result](result.txt) files to use for the test and to understand more what you have to do.

### Expected Functions

```java
import java.io.*;

public class Capitalize {
    public static void capitalize(String[] args) throws IOException {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.io.*;
import java.nio.file.Files;
import java.nio.file.Paths;

public class ExerciseRunner {
    public static void main(String[] args) throws IOException {
        Capitalize.capitalize(new String[]{"input", "output"});
        String expectedResult = new String(Files.readAllBytes(Paths.get("result")));
        String userOutput = new String(Files.readAllBytes(Paths.get("output")));
        System.out.println(expectedResult.equals(userOutput));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
true
$
```

### Notions

[Command-Line Arguments](https://docs.oracle.com/javase/tutorial/essential/environment/cmdLineArgs.html)
[File](https://docs.oracle.com/javase/7/docs/api/java/nio/file/Files.html)
[String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`CatInFile`](../CatInFile/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Reading a text file, transforming words, writing the result.

### Implementation milestones

1. Read the input file from `args[0]`.
2. Capitalise each word and collapse repeated spaces, as the provided pair shows (`  hello   world!` → `Hello World!`).
3. Write to `args[1]`.

### Independent test matrix

- [ ] Your output equals [`result.txt`](./result.txt) byte for byte for [`input.txt`](./input.txt).

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Files](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/nio/file/Files.html)
- [Java 17 API — String](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Capitalize); original Git blob `afe081e4e4831720270bf0c13c7901db20a13b2a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## CatInFile

### Instructions

Create a file named `CatInFile.java`.

Write a function `cat` that reads from standard input and write to file given as parameter.

> ⚠️ You may read from the input some binary content.

> 💡 Be aware of how much you read at once.

### Expected Functions

```java
import java.io.*;

public class CatInFile {
    public static void cat(String[] args) throws IOException {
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
        String input = "input file test\n";
        ByteArrayInputStream in = new ByteArrayInputStream(input.getBytes());
        System.setIn(in);
        CatInFile.cat(new String[]{"output"});
        String fileContent = new String(Files.readAllBytes(Paths.get("output")));
        System.out.println(fileContent.equals(input));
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
[Standard Input](https://docs.oracle.com/javase/8/docs/api/java/io/InputStream.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`Cat`](../Cat/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Reading from standard input and writing to a file.

### Implementation milestones

1. Read `System.in` in chunks and write to the file named in `args[0]`.

### Independent test matrix

- [ ] Binary input is preserved byte-for-byte.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java Tutorial — Basic I/O](https://docs.oracle.com/javase/tutorial/essential/io/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/CatInFile); original Git blob `c042d566e0e3966b153ba033bbce667fe38d2b8c`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

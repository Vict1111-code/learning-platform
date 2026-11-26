## Cat

### Instructions

Create a file named `Cat.java`.

Write a function `cat` that reads the content of the file given as the argument, and writes it's content to the standard output.

> ⚠️ The files can have some binary content.

> 💡 Be aware of how much you read at once.

### Expected Functions

```java
import java.io.*;

public class Cat {
    public static void cat(String[] args) throws IOException {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function :

```java
import java.io.*;

public class ExerciseRunner {
    public static void main(String[] args) throws IOException {
        PrintStream stdout = System.out;

        ByteArrayOutputStream outputStream = new ByteArrayOutputStream();
        PrintStream printStream = new PrintStream(outputStream);
        System.setOut(printStream);

        Cat.cat(new String[]{"input.txt"});
        String output = outputStream.toString();
        // Reset out to stdout
        System.setOut(stdout);
        System.out.println(output.equals("test input file\n"));

        ByteArrayOutputStream outputStream2 = new ByteArrayOutputStream();
        PrintStream printStream2 = new PrintStream(outputStream2);
        System.setOut(printStream2);

        Cat.cat(new String[]{});
        String output2 = outputStream2.toString();
        // Reset out to stdout
        System.setOut(stdout);
        System.out.println(output2.equals(""));
    }
}
```

and its output :

```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner
true
true
$
```

### Notions

[Command-Line Arguments](https://docs.oracle.com/javase/tutorial/essential/environment/cmdLineArgs.html)
[File](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/nio/file/Files.html)
[Standard Output](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/io/PrintStream.html)
[IOException](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/io/IOException.html)


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

Quest 1.

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Streaming bytes from a file to standard output with a buffer.

### Implementation milestones

1. Open the file with `FileInputStream` (or `Files.newInputStream`).
2. Copy in fixed-size chunks to `System.out`.
3. Flush the output.

### Independent test matrix

- [ ] Binary files copy unchanged.
- [ ] Large files do not load fully into memory.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — InputStream](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/io/InputStream.html)
- [Java Tutorial — Basic I/O](https://docs.oracle.com/javase/tutorial/essential/io/index.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/Cat); original Git blob `3b0a24a976a336265a5a91bb7037a92860101fa5`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

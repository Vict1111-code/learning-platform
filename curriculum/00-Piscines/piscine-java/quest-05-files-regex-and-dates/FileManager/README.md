## FileManager

### Instructions

Create a file `FileManager.java`.

Write a function `createFile` that creates a file with the name and the content as parameter.
Write a function `getContentFile` that returns the content of the file as parameter.  
Write a function `deleteFile` that deletes the file as parameter.

### Expected Functions
```java
public class FileManager {
    public static void createFile(String fileName, String content) throws IOException {
        // your code here
    }
    public static String getContentFile(String fileName) throws IOException {
        // your code here
    }
    public static void deleteFile(String fileName) {
        // your code here
    }
}
```

### Usage

Here is a possible ExerciseRunner.java to test your function : 
```java
import java.io.IOException;

public class ExerciseRunner {
    public static void main(String[] args) throws IOException {
        FileManager.createFile("file.txt", "Lorem ipsum");
        System.out.println(FileManager.getContentFile("file.txt"));
        FileManager.deleteFile("file.txt");
    }
}
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
Lorem ipsum
$ 
```

### Notions
[File](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/io/File.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`Capitalize`](../Capitalize/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Creating, reading and deleting files with `java.nio.file`.

### Implementation milestones

1. `createFile` writes the content.
2. `getContentFile` reads it back.
3. `deleteFile` removes it.

### Independent test matrix

- [ ] Round trip returns the same text.
- [ ] Deleting a missing file does not crash.

### Original audit and source boundaries

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Files](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/nio/file/Files.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/FileManager); original Git blob `8488c88f593151c5ead15cb648584534b42d7108`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

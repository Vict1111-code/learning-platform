## FileSearch

### Instructions

Create a file `FileSearch.java`.

Write a function `searchFile` that returns the path of the file in parameter. You need to start searching from a folder named `documents` at the root of the current folder.  
The file to search can be located inside nested subfolders.

### Expected Functions
```java
public class FileSearch {
    public static String searchFile(String fileName) {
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
        System.out.println(FileSearch.searchFile("file.txt"));
    }
}
```

Create the following arborescence : 
```
\ documents
| --- file.csv
| --- \ rep
      | --- example.txt
      | --- file2.csv
      | --- file2.xml
      | --- \ directory33
            | --- file.txt
            | --- test.png
      | --- \ directory22
            | --- test.gif
| --- \ directory435
      | ---test33.xls
          
```

and its output :
```shell
$ javac *.java -d build
$ java -cp build ExerciseRunner 
document/rep/directory33/file.txt
$ 
```

### Notions
[File](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/io/File.html)  

---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`FileManager`](../FileManager/README.md).

## Skills, Tech Stack & Concepts

Java 17. **Focus:** Recursive directory traversal.

### Implementation milestones

1. Walk `documents/` recursively (`Files.walk` or recursion).
2. Return the path in the format shown in the usage example.

### Independent test matrix

- [ ] Files in nested subfolders are found.
- [ ] Decide and test what happens when the file is missing.

### Original audit and source boundaries

**Statement inconsistency:** The statement does not say what to return when the file is not found. The original text above is left unchanged.

The official subject has no public peer-audit file. Compile and run with `javac *.java -d build` then `java -cp build ExerciseRunner`, using the statement's `ExerciseRunner` as a starting test.

## Learning Resources

- [Java 17 API — Files](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/nio/file/Files.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/java/piscine/FileSearch); original Git blob `b4643e5bf2e20f3aa71607fa0d8e561c35973010`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 5](../README.md) · [Java Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

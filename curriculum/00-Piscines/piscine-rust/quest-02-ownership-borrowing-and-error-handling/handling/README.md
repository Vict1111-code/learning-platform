## handling

### Instructions

Create a **function** `open_or_create` with two arguments:

- `path`, which represents a file path.
- `content`, which represents the content to be written to the file.

This function should try to open the file. If it does not exist, the file should be created.
The content should be appended to the file. This means it shouldn't replace whatever content is inside, but append to it.
Should anything go wrong, the function should panic.

### Expected Function

```rust
use std::path::Path;

pub fn open_or_create<P: AsRef<Path>>(path: &P, content: &str) {
    todo!()
}
```

### Usage

Here is a program to test your function

```rust
use std::fs;

fn main() {
    let path = "a.txt";

    handling::open_or_create(&path, "content to be written");

    let contents = fs::read_to_string(path).unwrap();
    println!("{}", contents);
}
```

And its output:

```console
$ cargo run
content to be written
$
```

### Notions

- [ErrorKind](https://doc.rust-lang.org/std/io/enum.ErrorKind.html)
- [File](https://doc.rust-lang.org/std/fs/struct.File.html)
- [OpenOptions](https://doc.rust-lang.org/std/fs/struct.OpenOptions.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Create a function open_or_create with two arguments: - path , which represents a file path. - content , which represents the content to be written to the file. This function should try to open the file. If it does not exist, the f
- **Concepts:** Option and Result, pattern matching and safe error handling.
- **Tech stack:** Rust, Cargo and Rust standard library subject to task constraints.
- **Prerequisites:** Values, variables, borrowing basics, ownership and type checking.
- **Learning outcome:** Explain the compiler's ownership and borrow rules, implement the exact function API, handle errors without unnecessary panics and test edge cases.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Rust Book: Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [Rust Book: Error Handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

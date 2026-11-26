## panic

### Instructions

Create a **function** that tries to open a file and panics if the file does not exist.

### Expected Function

```rust
pub fn open_file(s: &str) -> File {
    todo!()
}
```

### Usage

Here is a program to test your function:

```rust
use panic::*;
use std::fs::{self, File};

fn main() {
    let filename = "created.txt";
    File::create(filename).unwrap();

    println!("{:?}", open_file(filename));

    fs::remove_file(filename).unwrap();

    // this should panic!
    open_file(filename);
}
```

And its output:

```console
$ cargo run
File { fd: 3, path: ".../src/created.txt", read: true, write: false }

thread 'main' panicked at src/main.rs:
called `Result::unwrap()` on an `Err` value: Os { code: 2, kind: NotFound, message: "No such file or directory" }
...
$
```

---

## Skills, Tech Stack & Concepts

- **Source focus:** Create a function that tries to open a file and panics if the file does not exist. 
- **Core skills and concepts:** Rust structs, iteration, modularity and applied problem solving.
- **Tech stack:** Rust, Cargo, standard library and source-allowed crates.
- **Prerequisites:** Rust syntax, ownership, borrowing, structs, functions and collection processing.
- **Expected outcomes:** Decompose the problem into clear functions, implement exactly the stated API, test edge cases and discuss correctness and complexity.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust by Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard collections](https://doc.rust-lang.org/std/collections/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

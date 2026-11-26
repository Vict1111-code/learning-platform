## pangram

### Instructions

Create a **function** named `is_pangram` which returns `true` if the given string is a pangram.

A pangram is a sentence which uses every letter of the alphabet at least once.

Example: "The quick brown fox jumps over the lazy dog."

### Expected functions

```rust
pub fn is_pangram(s: &str) -> bool {
    todo!()
}
```

### Usage

Here is a program to test your function.

```rust
use pangram::*;

fn main() {
    println!(
        "{}",
        is_pangram("the quick brown fox jumps over the lazy dog!")
    );
    println!("{}", is_pangram("this is not a pangram!"));
}
```

And its output:

```console
$ cargo run
true
false
$
```

### Notions

- [patterns](https://doc.rust-lang.org/book/ch18-00-patterns.html)

---

## Skills, Tech Stack & Concepts

- **Source focus:** Create a function named is_pangram which returns true if the given string is a pangram. A pangram is a sentence which uses every letter of the alphabet at least once. Example: "The quick brown fox jumps over the lazy dog." 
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

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

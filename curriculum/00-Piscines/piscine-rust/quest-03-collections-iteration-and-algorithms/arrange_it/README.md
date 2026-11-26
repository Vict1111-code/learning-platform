## arrange_it

### Instructions

Create a **function** named `arrange_phrase`, that takes a string literal, _sorts_ the words and returns it. Each word will contain a number that indicates the position of that word.

### Expected Functions

```rust
pub fn arrange_phrase(phrase: &str) -> String {
}
```

> Your heap allocations will be monitored to ensure that you do not make too many allocations, and that your allocations are reasonably sized.

### Usage

Here is a program to test your function

```rust
use arrange_it::*;

fn main() {
    println!("{}", arrange_phrase("is2 Thi1s T4est 3a"));
}
```

And its output

```console
$ cargo run
This is a Test
$
```

### Notions

- [stack and heap](https://doc.rust-lang.org/1.22.0/book/first-edition/the-stack-and-the-heap.html)
- [str](https://doc.rust-lang.org/std/primitive.str.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Create a function named arrange_phrase , that takes a string literal, _sorts_ the words and returns it. Each word will contain a number that indicates the position of that word. 
- **Concepts:** Rust structs, enums, iterators, algorithm design and lifetimes.
- **Tech stack:** Rust, Cargo, compiler and relevant standard traits.
- **Prerequisites:** Rust ownership, types, structs/enums and functions; traits and generic syntax as appropriate.
- **Expected outcomes:** Implement a type-safe API, explain generic constraints and borrowing decisions, handle invalid states and test the original requirements.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book: Generics and Traits](https://doc.rust-lang.org/book/ch10-00-generics.html)
- [Rust Book: Closures](https://doc.rust-lang.org/book/ch13-01-closures.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

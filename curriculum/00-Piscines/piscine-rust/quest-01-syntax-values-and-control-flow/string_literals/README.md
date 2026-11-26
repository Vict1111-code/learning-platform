## string literals

### Instructions

Create the following functions:

- `is_empty`: that returns `true` if the string is empty.
- `is_ascii`: that returns `true` if all characters are within the ASCII range.
- `contains`: that returns `true` if the string contains the given pattern.
- `split_at`: that divides a string in two returning a tuple.
- `find`: that returns the index of the first character of a given string that matches the pattern.

### Expected functions

```rust
pub fn is_empty(v: &str) -> bool {
}

pub fn is_ascii(v: &str) -> bool {
}

pub fn contains(v: &str, pat: &str) -> bool {
}

pub fn split_at(v: &str, index: usize) -> (&str, &str) {
}

pub fn find(v: &str, pat: char) -> usize {
}
```

> You mustn't allocate to the heap in any of these functions.

### Usage

Here is a program to test your function

```rust
use string_literals::*;

fn main() {
    println!("{}", is_empty(""));
    println!("{}", is_ascii("rust"));
    println!("{}", contains("rust", "ru"));
    println!("{:?}", split_at("rust", 2));
    println!("{}", find("rust", 'u'));
}
```

And its output

```console
$ cargo run
true
true
true
("ru", "st")
1
$
```

### Notions

- [stack and heap](https://doc.rust-lang.org/1.22.0/book/first-edition/the-stack-and-the-heap.html)
- [Literals](https://doc.rust-lang.org/rust-by-example/primitives/literals.html)

---

## Skills, Tech Stack & Concepts

- **Task objective:** Create the following functions: - is_empty : that returns true if the string is empty. - is_ascii : that returns true if all characters are within the ASCII range. - contains : that returns true if the string contains the given pattern
- **Concepts:** Rust primitive types, expressions, loops, arrays, tuples and function signatures as required by the task.
- **Tech stack:** Rust compiler, Cargo, terminal and source-permitted crates.
- **Prerequisites:** Programming fundamentals, Rust syntax and earlier quest exercises.
- **Expected learning:** Write type-correct Rust code, respect ownership rules, test boundary cases and explain control flow.
- **Difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Cargo Book](https://doc.rust-lang.org/cargo/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

## talking

### Instructions

Build the function `talking` which will allow you to talk with your computer.

Its answers will be created by you following the rules below.

- It answers `"There is no need to yell, calm down!"` if you yell at it. For example `"LEAVE ME ALONE!"`. It considers yelling when all the letters are uppercase.
- It answers `"Sure."` if you ask it something without yelling. For example `"Is everything ok with you?"`.
- It answers `"Quiet, I am thinking!"` if you yell a question at it. For example: `"HOW ARE YOU?"`.
- It says `"Just say something!"` if you don't say anything.
- It answers `"Interesting"` to anything else.

### Expected functions

```rust
pub fn talking(text: &str) -> &str {
    todo!()
}
```

### Usage

Here is a program to test your function.

```rust
use talking::*;

fn main() {
    println!("{:?}", talking("JUST DO IT!"));
    println!("{:?}", talking("Hello how are you?"));
    println!("{:?}", talking("WHAT'S GOING ON?"));
    println!("{:?}", talking("something"));
    println!("{:?}", talking(""));
}
```

And its output:

```console
$ cargo run
"There is no need to yell, calm down!"
"Sure."
"Quiet, I am thinking!"
"Interesting"
"Just say something!"
$
```

### Notions

- [patterns](https://doc.rust-lang.org/book/ch18-00-patterns.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:**  talking Instructions Build the function talking which will allow you to talk with your computer. Its answers will be created by you following the rules below. - It answers "There is no need to yell, calm down!" if y
- **Concepts:** Applied Rust programming, error handling, collections, algorithmic reasoning and data modeling as required by the source.
- **Tech stack:** Rust, Cargo and task-specified standard library or crates.
- **Prerequisites:** Ownership, borrowing, structs/enums, collections, iteration and testing.
- **Expected outcomes:** Implement the exact behavior, consider boundary conditions, produce test evidence and explain the ownership and type decisions.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

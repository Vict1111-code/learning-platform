## to_url

### Instructions

Create a **function** named `to_url` which takes a string and substitutes every ASCII space with `"%20"`.

### Expected functions

```rust
pub fn to_url(s: &str) -> String {
}
```

### Usage

Here is a program to test your function.

```rust
use to_url::*;

fn main() {
    let s = "Hello, world!";
    println!("'{}' parsed as an URL becomes '{}'", s, to_url(s));
}
```

And its output

```console
$ cargo run
'Hello, world!' parsed as an URL becomes 'Hello,%20world!'
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function named to_url which takes a string and substitutes every ASCII space with "%20" . 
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

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

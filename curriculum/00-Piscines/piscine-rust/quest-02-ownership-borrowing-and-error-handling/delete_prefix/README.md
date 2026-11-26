## delete_prefix

### Instructions

Define the function `delete_prefix` which returns the string slice `s` with the `prefix` removed. It should be wrapped in `Some`. If `prefix` is not a prefix of `s`, then `delete_prefix` returns `None`.

### Expected Function

```rust
pub fn delete_prefix(prefix: &str, s: &str) -> Option<&str> {
    todo!()
}
```

### Usage

Here is a program to test your function.

```rust
use delete_prefix::*;

fn main() {
    println!("{:?}", delete_prefix("ab", "abcdefghijklmnop"));
    println!("{:?}", delete_prefix("x", "abcdefghijklmnop"));
}
```

And its output:

```console
$ cargo run
Some("cdefghijklmnop")
None
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Define the function delete_prefix which returns the string slice s with the prefix removed. It should be wrapped in Some . If prefix is not a prefix of s , then delete_prefix returns None . 
- **Skills and concepts:** Rust application design, errors and program behavior.
- **Tech stack:** Rust, Cargo, standard collection APIs and source-permitted crates.
- **Prerequisites:** Rust borrowing, structs, enums, loops, collections and functions.
- **Expected learning:** Fulfill the given function contract, reason about ownership, test edge cases and explain complexity when appropriate.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

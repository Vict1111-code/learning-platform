## string_permutation

### Instructions

Define the **function** `is_permutation`, that returns `true` if the string `s1` is a permutation of `s2`.

`s1` is a permutation of `s2` if all the elements in `s1` appear the same number of times in `s2`, and all the characters in `s1` appear in `s2` even if they are in different order.

### Expected Function

```rust
pub fn is_permutation(s1: &str, s2: &str) -> bool {
}
```

### Usage

Here is a program to test your function.

```rust
use string_permutation::*;

fn main() {
    let word = "thought";
    let word1 = "thougth";

    println!(
        "Is {:?} a permutation of {:?}? = {}",
        word,
        word1,
        is_permutation(word, word1)
    );
}
```

And its output

```console
$ cargo run
Is "thought" a permutation of "thougth"? = true
$
```

### Notions

- [hash maps](https://doc.rust-lang.org/book/ch08-03-hash-maps.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Define the function is_permutation , that returns true if the string s1 is a permutation of s2 . s1 is a permutation of s2 if all the elements in s1 appear the same number of times in s2 , and all the characters in s1 appear in s2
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

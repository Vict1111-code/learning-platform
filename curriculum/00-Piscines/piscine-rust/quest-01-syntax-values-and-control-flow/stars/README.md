## stars

### Instructions

Create a function named `stars` that takes a `u32` as an argument and returns a `String` of stars (asterisks). The number of stars returned is 2^n (2 to the `n`th power).

### Expected functions

```rust
pub fn stars(n: u32) -> String {

}
```

### Usage

Here is a program to test your function.

```rust
use stars::stars;

fn main() {
    println!("{}", stars(1));
    println!("{}", stars(4));
    println!("{}", stars(5));
}
```

And its output:

```console
$ cargo run
**
****************
********************************
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function named stars that takes a u32 as an argument and returns a String of stars (asterisks). The number of stars returned is 2^n (2 to the n th power). 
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

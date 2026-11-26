## doubtful

### Instructions

Create a function named `doubtful` which appends a question mark to every string passed to it. It must not return a value.

### Expected functions

```rust
pub fn doubtful(s: /*give the correct type*/ ) {
}
```

You'll need to complete the function signature, so that it works properly with the usage example. You'll also need to complete the usage if you plan to use it.

### Usage

Here is a program to test your function

```rust
use doubtful::*;

fn main() {
    let mut s = "Hello".to_owned();

    println!("Before changing the string: {}", s);

    doubtful(&mut s);

    println!("After changing the string: {}", s);
}
```

And its output

```console
$ cargo run
Before changing the string: Hello
After changing the string: Hello?
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function named doubtful which appends a question mark to every string passed to it. It must not return a value. 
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

**Navigation:** [↑ Quest 1](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

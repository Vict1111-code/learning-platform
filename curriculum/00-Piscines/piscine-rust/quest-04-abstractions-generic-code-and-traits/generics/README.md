## generics

### Instructions

Create a **function** named `identity` which receives an argument of any type and returns it.

### Expected Function (signature to be completed)

```rust
pub fn identity(v: _) -> _ {
	todo!()
}
```

### Usage

Here is a program to test your function.

```rust
use generics::*;

fn main() {
	println!("{}", identity("Hello, world!"));
	println!("{}", identity(3));
}
```

And its output:

```console
$ cargo run
Hello, world!
3
$
```

### Notions

- [Generics](https://doc.rust-lang.org/book/ch10-01-syntax.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function named identity which receives an argument of any type and returns it. 
- **Concepts:** Rust generics, value semantics, standard collections and algorithms.
- **Tech stack:** Rust, Cargo and standard collections / approved crates.
- **Prerequisites:** Ownership, borrowing, loops, arrays, vectors and functions.
- **Expected learning:** Demonstrate type-safe data manipulation, understand ownership across iteration, test normal and pathological cases and justify algorithmic complexity.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Rust Book: Collections](https://doc.rust-lang.org/book/ch08-00-common-collections.html)
- [Rust By Example: Iterators](https://doc.rust-lang.org/rust-by-example/trait/iter.html)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 4](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

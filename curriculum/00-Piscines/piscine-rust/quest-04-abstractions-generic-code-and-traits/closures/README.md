## closures

### Instructions

Using closures and iterators create a **function**, that returns the first 50 even numbers squared in a `Vec<i32>`.

### Expected Functions

```rust
fn first_fifty_even_square() -> Vec<i32> {

}
```

### Usage

Here is a program to test your function.

```rust
use closures::*;

fn main() {
	println!("Hello, world!");
	let v1 = first_fifty_even_square();

	println!("All elements in {:?}, len = {}", v1, v1.len());
}
```

And its output:

```console
$ cargo run
All elements in [4, 16, 36, ..., 10000], len = 50
$
```

### Notions

[Iterators and Closures](https://doc.rust-lang.org/book/ch13-00-functional-features.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Using closures and iterators create a function , that returns the first 50 even numbers squared in a Vec<i32> . 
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

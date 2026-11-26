## lalgebra_vector

### Instructions

A vector in linear algebra is defined as "anything that can be added, and that can be multiplied by a scalar".

Define the associated function `dot`, that calculates the dot product between two vectors. If the vectors are of different lengths, return `None`.

Note: `Vector` must implement at least `Debug` and `PartialEq`.

### Expected Functions and Structure

```rust
use std::ops::Add;

#[derive(Debug, PartialEq)]
pub struct Vector<T: Scalar>(pub Vec<T>);

impl Add<_> for Vector<_> {
}

impl Vector<_> {
	pub fn dot(self, rhs: Self) -> Option<T> {
		todo!()
	}
}
```

### Usage

Here is a program to test your function.

```rust
use lalgebra_vector::*;

fn main() {
	println!("{:?}", Vector(vec![1, 3, -5]).dot(Vector(vec![4, -2, -1])));
	println!("{:?}", Vector(vec![1, 3, -5]) + Vector(vec![4, -2, -1]));
}
```

And its output:

```console
$ cargo run
Some(3)
Some(Vector([5, 1, -6]))
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** A vector in linear algebra is defined as "anything that can be added, and that can be multiplied by a scalar". Define the associated function dot , that calculates the dot product between two vectors. If the vectors are 
- **Skills and concepts:** algorithms, typed collections and correctness.
- **Tech stack:** Rust, Cargo, standard collection APIs and source-permitted crates.
- **Prerequisites:** Rust borrowing, structs, enums, loops, collections and functions.
- **Expected learning:** Fulfill the given function contract, reason about ownership, test edge cases and explain complexity when appropriate.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)

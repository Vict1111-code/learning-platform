## matrix_multiplication

### Instructions

- Define a `struct` named `Matrix` as a tuple of two tuples. The nested tuple will contain two `i32`.

- Create a **function** named `multiply` that receives a `Matrix` and an `i32` and returns the `Matrix` with each number multiplied by the second argument.

```rust
pub fn multiply(m: Matrix, multiplier: i32) -> Matrix {
    todo!()
}
```

`Matrix` must implement `Debug`, `PartialEq` and `Eq`. You can use `derive`.

> Remember that you are defining a library, so any element that can be called from an external crate must be made public.

### Usage

Here is a possible program to test your function

```rust
use matrix_multiplication::*;

fn main() {
    let matrix = Matrix((1, 3), (4, 5));
    println!("Original matrix {:?}", matrix);
    println!("Matrix after multiply {:?}", multiply(matrix, 3));
}
```

And its output:

```console
$ cargo run
Original matrix Matrix((1, 3), (4, 5))
Matrix after multiply Matrix((3, 9), (12, 15))
$
```

### Notions

- [Defining a struct](https://doc.rust-lang.org/stable/book/ch05-01-defining-structs.html)

- [The Tuple Type](https://doc.rust-lang.org/stable/book/ch03-02-data-types.html)

- [Tuples](https://doc.rust-lang.org/rust-by-example/primitives/tuples.html)

- [Tuple Structs without Named Fields](https://doc.rust-lang.org/stable/book/ch05-01-defining-structs.html)

- [Adding Useful Functionality with Derived Traits](https://doc.rust-lang.org/stable/book/ch05-02-example-structs.html)

- [Chapter 7](https://doc.rust-lang.org/stable/book/ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html)


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust fundamentals covering functions, borrowing, arrays/collections and source-level type signatures. For `matrix_display`, complete introductory traits; for `macro_map`, review macro_rules syntax and crate/module paths.

## Skills, Tech Stack & Concepts

Rust APIs, ownership, compilation, standard library abstractions, edge-case testing and algorithm reasoning. **Focus:** Implement the exact tuple-based Matrix structure and integer scalar multiplication.

### Implementation checkpoints

1. Read the full original contract and preserve every required public API/type.
2. Identify and independently test valid, boundary and invalid input cases.
3. Implement without changing provided original examples.
4. Explain complexity, ownership implications and any original ambiguity.

### Assessment caveat

The pinned official subject directory contains no original public `audit/`; do not invent grading checks, solutions or unsupported dependencies.

## Learning Resources

- [The Rust Programming Language](https://doc.rust-lang.org/book/)
- [The Rust standard library](https://doc.rust-lang.org/std/)
- [Rust tests](https://doc.rust-lang.org/book/ch11-00-testing.html)

### Source provenance

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/matrix_multiplication/README.md); original Git blob `26e9487f7bff681f3f1afaec93837827f2256fcd`. Original statement before this divider is unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
